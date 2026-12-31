# Release notes

<!-- do not remove -->

## 2026.11.18.post6

### New Features

- Adopt `fastspec` `op.pages()`, decode typed objects in `StripeTransport`, and update `how_to` guides ([#31](https://github.com/AnswerDotAI/faststripe/pull/31)), thanks to [@jph00](https://github.com/jph00)


## 2026.11.18.post5

### New Features

- Add StripeApi.service_metadata for webhook routing ([#30](https://github.com/AnswerDotAI/faststripe/pull/30)), thanks to [@jph00](https://github.com/jph00)


## 2026.11.18.post4

### Bug Fixes

- Encode nested lists correctly in Stripe form fields ([#29](https://github.com/AnswerDotAI/faststripe/pull/29)), thanks to [@jph00](https://github.com/jph00)


## 2026.11.18.post3

### Bug Fixes

- Clean up interrupted listeners and update the schema before the package version ([#28](https://github.com/AnswerDotAI/faststripe/pull/28)), thanks to [@jph00](https://github.com/jph00)


## 2026.11.18.post2

### New Features

- Remove the obsolete generated Stripe endpoint table ([#27](https://github.com/AnswerDotAI/faststripe/pull/27)), thanks to [@jph00](https://github.com/jph00)


## 2026.11.18.post1

### New Features

- Port runtime nbdev imports to fastship, fix mk_pyi.py f-string, and migrate layout ([#25](https://github.com/AnswerDotAI/faststripe/pull/25)), thanks to [@jph00](https://github.com/jph00)

### Bug Fixes

- Report missing webhook signatures consistently ([#26](https://github.com/AnswerDotAI/faststripe/pull/26)), thanks to [@jph00](https://github.com/jph00)


## 2026.11.18.post0

### Bugs Squashed

- Normalize Stripe spec versions to PEP 440 and use fastcore.project.`set_version` ([#24](https://github.com/AnswerDotAI/faststripe/pull/24)), thanks to [@jph00](https://github.com/jph00)


## 2026.09.30.1

### New Features

- Add events param to `stripe_listen`, defaulting to --all-snapshot, and pass --skip-update ([#23](https://github.com/AnswerDotAI/faststripe/issues/23))


## 2026.09.30.0

### New Features

- Update to latest ([#22](https://github.com/AnswerDotAI/faststripe/issues/22))


## 2026.05.27.3

### New Features

- Add `stripe_listen` and `stripe_trigger`, driving the Stripe CLI from Python ([#21](https://github.com/AnswerDotAI/faststripe/pull/21)), thanks to [@jph00](https://github.com/jph00)

### Bugs Squashed

- Update CLI flags for fastcore.script hyphenation ([#20](https://github.com/AnswerDotAI/faststripe/pull/20)), thanks to [@jph00](https://github.com/jph00)


## 2026.05.27.2

### New Features

- Switch to fasttransport AsyncTransport and httpx2 ([#19](https://github.com/AnswerDotAI/faststripe/issues/19))


## 2026.05.27.1

### New Features

- Use fastcore.apisurface.`mk_groups` instead of fastspec private `_build_groups` ([#18](https://github.com/AnswerDotAI/faststripe/issues/18))


## 2026.05.27.0

### New Features

- Update Stripe spec to 2026-05-27: new payment methods, webhook verifier improvements, and API enhancements ([#17](https://github.com/AnswerDotAI/faststripe/pull/17)), thanks to [@ncoop57](https://github.com/ncoop57)

## 2026.04.22.0

### New Features

- Migrated to `fastspec` for openapi parsing ([#16](https://github.com/AnswerDotAI/faststripe/pull/16))
- added webhook handling & publishable key ([#15](https://github.com/AnswerDotAI/faststripe/pull/15)), thanks to [@kafkasl](https://github.com/kafkasl)
- Add StripeError exception for better error handling ([#14](https://github.com/AnswerDotAI/faststripe/pull/14)), thanks to [@ncoop57](https://github.com/ncoop57)


## 2026.01.28.3

### New Features

- Add StripeApiAsync ([#13](https://github.com/AnswerDotAI/faststripe/issues/13))


## 2026.01.28.1

- add missing dep


## 2026.01.28.0

- update stripe


## 2025.11.17.4

### Bugs Squashed

- List quary parameters not properly encoded


## 2025.11.17.3

### New Features

- Highlevel API uses pagination
- Consolidated paged api into core module


## 2025.11.17.1

### New Features

- Add default key names ([#11](https://github.com/AnswerDotAI/faststripe/issues/11))


## 2025.11.17.0

- update stripe


## 2025.09.30.0

- update stripe


## 2025.08.27.0

- update stripe


## 2025.06.30.0

### New Features

- refactor faststripe to use features from ghapi ([#9](https://github.com/AnswerDotAI/faststripe/issues/9))
- add llms.txt ([#7](https://github.com/AnswerDotAI/faststripe/issues/7))
- allow users to set quantity for one-time payments ([#6](https://github.com/AnswerDotAI/faststripe/issues/6))


## 2025.05.28.1

### New Features

- add kwargs to one-time and subscription payments to allow more customization ([#3](https://github.com/AnswerDotAI/faststripe/issues/3))

### Bugs Squashed

- fix list items in docs ([#4](https://github.com/AnswerDotAI/faststripe/issues/4))



## 2025.05.28

### New Features

- tie faststripe version to stripe api version ([#2](https://github.com/AnswerDotAI/faststripe/issues/2))


## 0.0.1

- Initial release!
