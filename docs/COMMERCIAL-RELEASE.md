# Commercial Windows release checklist

The public updater currently serves the community installer through [ShiurListener](https://github.com/dakulefsky/ShiurListener). The signed candidate workflow builds and tests commercial candidates in ShiurPlayer without activating the public update channel.

## 1. Confirm the product and distribution rights

- Record the legal publisher, owning entity, support contact, sales territories, distribution channel, and whether the app is free, a one-time purchase, or licensed by subscription.
- Have the owner select the application's license and customer terms. A public source repository alone does not grant customers a license or assign ownership. Review the logo, contributions, and existing release terms before distributing a paid build.
- Review the shipped components before commercial distribution. Record exact versions, file hashes, licenses, corresponding source and required notices. VideoLAN documents different terms for libVLC and some modules. Review each shipped VLC module and the codec rights for the selected territories.
- Resolve the speech model's distribution rights. Hush v1.0.0 declares Apache-2.0 and its training-data notice includes ESC-50 under CC BY-NC 3.0. Review the exact model and dataset provenance with counsel or obtain documentation from the rights holder. The commercial candidate now excludes the model/runtime and disables the community update path. Reintroduce the model only after the rights review is documented. See the [redistribution review](REDISTRIBUTION.md) for the exact files, VLC exclusions, and open codec questions.
- Review Python 3.13.17, Tcl/Tk, Go, and Rubik using the complete upstream notices in the bundle. Check the Go version actually used at build time. Keep third-party notices and required source available alongside the installer.

Primary references: [VideoLAN licensing FAQ](https://docs.videolan.me/vlc-user/desktop/3.0/en/support/faq/legalconcerns.html), [Hush v1.0.0 license](https://github.com/pulp-vision/Hush/blob/v1.0.0/LICENSE), [Hush dataset inventory](https://github.com/pulp-vision/Hush/blob/v1.0.0/DATASETS.md).

## 2. Configure a public-trust signing identity

1. Use a trusted Authenticode service that can verify the legal publisher. For the GitHub workflow in this repository, configure a Microsoft Artifact Signing public-trust certificate profile, subject to its eligibility and region requirements.
2. Create the `commercial-signing` GitHub Actions environment. Restrict it to main, configure reviewers as appropriate, and grant the workload identity only the signer role at the Azure certificate profile used for this product.
3. Set environment variables `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `SIGNING_ENDPOINT`, `SIGNING_ACCOUNT`, `SIGNING_PROFILE`, and `SIGNING_PUBLISHER`. The last value is the exact publisher name returned by Windows for the trusted certificate. Use GitHub OIDC with the environment-bound federated subject. Keep private keys out of GitHub and support conversations.
4. Run **Build signed commercial candidate** on main. It signs both app launchers, rebuilds their payload into setup, signs setup, verifies trust, timestamp and expected publisher, refreshes the hash over the signed bytes, and tests installation and repair on Windows. A missing or invalid signature fails the job.

Primary reference: [Microsoft Artifact Signing integrations](https://learn.microsoft.com/en-us/azure/artifact-signing/how-to-signing-integrations).

## 3. Validate the customer experience

- Verify installation, upgrade from the current public version, repair, and rollback on clean supported Windows systems. Verify desktop/Start menu shortcuts, pinned taskbar behavior, Hebrew and English, and 100%, 125% and 150% display scaling.
- Exercise large folders, removable/network folders, interrupted copies, Bluetooth media controls and playback through real speakers. Use permission-cleared representative recordings to evaluate speech clarity, processing time and artifacts if the model is shipped.
- Write public privacy, support, refund and licensing terms for the selected sales model and jurisdiction. This application stores recording paths and listening data locally. Update checks contact GitHub when requested. Verify the actual sales/support services separately.

## 4. Publish and support

- Approve the exact signed installer and portable package after rights, privacy and QA review. Publish the artifacts with matching version, notes, checksums and license materials. Update the community channel only if that channel is intended to receive this package.
- The existing ShiurListener release workflow builds unsigned community installers. Wire the approved signed artifact into a distinct commercial publication path before selling or switching the existing updater to signed releases. Do not rebuild a verified artifact after signing.
- Test a public download and in-app upgrade from an older installation, and check that user files and listening positions survive. Record the release owner, rollback procedure, expected support hours and escalation route.
