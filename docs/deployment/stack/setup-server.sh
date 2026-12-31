#!/usr/bin/env bash
# Makes a new Ubuntu server look after itself. Once, on the first day, and again whenever this file changes:
#   sudo ./setup-server.sh
#   1. the security updates of Ubuntu and of Docker install themselves; the server restarts at 04:30 when one needs it
#   2. every night at 01:15 a copy (backup.sh, and offsite.sh); every Sunday the copy outside is read back whole at 02:15,
#      and PostgreSQL and Caddy are updated at 03:00 (update.sh). A night the server was off is made up when it is on
#   3. the system's own log takes 300 MB at most
#   4. a server with less than 6 GB of memory and no swap gets 2 GB of swap, for a moment of need
# The hours are the server's own (UTC on most). It opens no port and changes no password.
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo 'Run it with sudo.' >&2; exit 1; }
here=$(cd "$(dirname "$0")" && pwd)
owner=$(stat -c %U "$here")
[[ "$here" != *' '* ]] || { echo 'The folder may not have a space in its name.' >&2; exit 1; }
runuser -u "$owner" -- docker compose version > /dev/null || { echo "Docker is missing, or $owner may not use it: usermod -aG docker $owner" >&2; exit 1; }

# A new server is often updating itself at this very moment, and lets nobody else in: up to ten minutes of patience.
for try in {1..40}; do
  if apt-get update -q; then break; fi
  [ "$try" -lt 40 ] || { echo 'The list of packages could not be read for ten minutes.' >&2; exit 1; }
  echo 'Waiting for the update that is running now...'; sleep 15
done
DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=600 install -y -q unattended-upgrades
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'END'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
END
# Added to Ubuntu's own list (its security updates), which stays as it is.
cat > /etc/apt/apt.conf.d/60tajweed-upgrades <<'END'
Unattended-Upgrade::Allowed-Origins { "Docker:${distro_codename}"; };
Unattended-Upgrade::Automatic-Reboot "true";
Unattended-Upgrade::Automatic-Reboot-WithUsers "true";
Unattended-Upgrade::Automatic-Reboot-Time "04:30";
END
systemctl enable --now apt-daily.timer apt-daily-upgrade.timer

mkdir -p /etc/systemd/journald.conf.d
printf '[Journal]\nSystemMaxUse=300M\n' > /etc/systemd/journald.conf.d/60-tajweed.conf
systemctl restart systemd-journald

job() { # name, when, command, what it is
  cat > "/etc/systemd/system/tajweed-$1.service" <<END
[Unit]
Description=Tajweed: $4
Requires=docker.service
After=docker.service network-online.target
Wants=network-online.target

[Service]
Type=oneshot
User=$owner
WorkingDirectory=$here
ExecStart=/usr/bin/flock $here/.job.lock $here/$3
END
  cat > "/etc/systemd/system/tajweed-$1.timer" <<END
[Unit]
Description=Tajweed: $4

[Timer]
OnCalendar=$2
Persistent=true

[Install]
WantedBy=timers.target
END
}
job backup '*-*-* 01:15:00' 'backup.sh' 'the copy of every night'
job offsite-check 'Sun *-*-* 02:15:00' 'offsite.sh check' 'the copy outside the server, read back'
job update 'Sun *-*-* 03:00:00' 'update.sh' 'the small updates of PostgreSQL and Caddy'
systemctl daemon-reload
systemctl enable --now tajweed-backup.timer tajweed-offsite-check.timer tajweed-update.timer

memory=$(awk '/^MemTotal/ {print int($2 / 1024)}' /proc/meminfo)
if [ "$memory" -lt 6000 ] && [ -z "$(swapon --noheadings)" ] && [ ! -e /swapfile ]; then
  fallocate -l 2G /swapfile && chmod 600 /swapfile && mkswap /swapfile > /dev/null && swapon /swapfile
  echo '/swapfile none swap sw 0 0' >> /etc/fstab
fi

systemctl list-timers --no-pager 'tajweed-*' 'apt-daily*'
echo 'Done. Looking later: systemctl list-timers · systemctl --failed · journalctl -u tajweed-backup'
