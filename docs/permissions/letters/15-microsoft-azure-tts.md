# Microsoft Azure — keeping text-to-speech audio after the subscription ends (drafted 2026-12-02)

| | |
| --- | --- |
| **To** | Microsoft Azure — billing and subscription support (Azure AI Speech, text to speech) |
| **Where** | **A support request in the Azure portal**: https://azure.microsoft.com/en-us/support/create-ticket/ (checked 2026-12-02) → «Create a support request» → issue type **Billing** (or «Subscription management») — free on every subscription, including pay-as-you-go. It needs an Azure account first; creating the account does not charge anything until a paid service is used. Second choice (public, not binding): Microsoft Q&A, tag Azure Speech — https://learn.microsoft.com/en-us/answers/tags/402/azure-speech |
| **Why** | The read-aloud feature (`docs/plan/read-aloud-plan.md` §10 – §12): the audio would be made once on the paid tier, kept on our own server, and the subscription may later be cancelled. The Product Terms grant use of the output of prebuilt neural voices to paid-tier customers with no time limit, but do not say in so many words that the right survives the end of the subscription (§12) |
| **Keep** | Their answer in `docs/permissions/answers/15-microsoft-azure-<date>.md`, and a saved copy (PDF) of the Product Terms page on the day of purchase |
| **Status** | ☐ ready — the author sends it (after creating the Azure account). **Changed 2026-12-06:** real-time synthesis instead of batch, and question 5 — the Quran Foundation's condition (`../answers/17-quran-foundation-2026-12-06.md`) |

---

**Subject:** Text to speech (prebuilt neural voices): may we keep using stored audio after cancelling the subscription?

Hello,

I am building a free, non-commercial application — «Tajweed - The Noble Quran and Its Sciences» — for the web,
Android and iPhone. It has no advertisements, no accounts and no payments.

We are considering Azure AI Speech text to speech, **paid tier (pay-as-you-go)**, with **prebuilt neural voices**
(for example ar-SA-HamedNeural and ar-EG-ShakirNeural, and male voices in other languages) to read texts aloud in the
app. Our plan:

1. Generate each audio file **once**, on the paid tier, with the **real-time** synthesis API (not batch synthesis,
   so that no input text is stored).
2. Store the files on **our own server** and serve them to the app's users from there (the app tells users the voice
   is synthetic).
3. Generate again only when a text changes.

The Microsoft Product Terms say: "For Customers of the paid tier TTS Service only, Customer may use the audio output
of prebuilt neural voices generated using the TTS Service, including for commercial purposes."

Our questions:

1. If we **cancel the subscription** later, may we **continue to store and publicly serve** the audio files that were
   generated while we were on the paid tier — indefinitely, without any further payment or subscription?
2. Is there any obligation to delete those files, or any limit on how long we may use them?
3. Is any attribution required, beyond telling users that the voice is synthetic?
4. If a prebuilt voice is later retired, may we keep using the audio already generated with it?
5. Some of our texts are licensed to us on the condition that the speech service **neither keeps the text nor uses
   it to train its models**. Your page «Data, privacy, and security for text to speech» says the real-time API does
   not retain the text. Can you confirm in writing that text sent to the real-time API with prebuilt neural voices
   is **not stored, logged or used to train or improve any Microsoft model**?

A written answer would let us document the rights for our users and for the app stores.

Thank you,

Omar Sherif
Developer of «Tajweed - The Noble Quran and Its Sciences»
[e-mail]
