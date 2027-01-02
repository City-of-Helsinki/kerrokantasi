# Changelog

## [3.1.3](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v3.1.2...kerrokantasi-v3.1.3) (2027-01-02)


### Dependencies

* Bump sqlparse from 0.6.0 to 0.6.1 ([0992bab](https://github.com/City-of-Helsinki/kerrokantasi/commit/0992bab3227eaedfa8b908991e359fe473761e47))

## [3.1.2](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v3.1.1...kerrokantasi-v3.1.2) (2026-12-16)


### Bug Fixes

* Recalculate votes after undeleting comment ([38ffdc6](https://github.com/City-of-Helsinki/kerrokantasi/commit/38ffdc64f1adbf92853e5eb4f4269c2f370babbd))


### Dependencies

* Bump django from 5.2.17 to 5.2.20 ([1556965](https://github.com/City-of-Helsinki/kerrokantasi/commit/15569658c7bc98983bbc85208e645ed413fef27b))

## [3.1.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v3.1.0...kerrokantasi-v3.1.1) (2026-11-23)


### Bug Fixes

* Handle public media CORS and Sentry preflight in uWSGI ([6f799fa](https://github.com/City-of-Helsinki/kerrokantasi/commit/6f799fa7ddf4187c05d9366bb2ddf3cea7d0efd9))

## [3.1.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v3.0.0...kerrokantasi-v3.1.0) (2026-11-18)


### Features

* Add cleanup command for orphan section images ([5881883](https://github.com/City-of-Helsinki/kerrokantasi/commit/588188361aea92b1f45b58f0e08b475e4390d87d))
* Add multipart upload support to root image endpoint ([2e3c62f](https://github.com/City-of-Helsinki/kerrokantasi/commit/2e3c62fe3506f0c2a27d138b713edc13bef975ba))
* Allow section image uploads without a section ([c6d2326](https://github.com/City-of-Helsinki/kerrokantasi/commit/c6d23263556b3670ac8ff213ea17ac32f2193ac1))
* Duplicate inline image instances when copying hearings ([659aaa9](https://github.com/City-of-Helsinki/kerrokantasi/commit/659aaa9098b79de74420f58577c0f467f1b9f36a))
* Randomize image upload filenames ([e216ce8](https://github.com/City-of-Helsinki/kerrokantasi/commit/e216ce8e2495655f43b629d8c125cc4516dac1b1))
* Support separate uploads for WYSIWYG editor inline images ([55bc7f5](https://github.com/City-of-Helsinki/kerrokantasi/commit/55bc7f5e021edb4cfe7b690d532de3c8ce5c4d8a))


### Bug Fixes

* Properly track users who modify or delete images and sections ([455b2e2](https://github.com/City-of-Helsinki/kerrokantasi/commit/455b2e272b87da9379cde997c82e3de6975dcdac))

## [3.0.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.14...kerrokantasi-v3.0.0) (2026-11-18)


### ⚠ BREAKING CHANGES

* remove image upload for comments

### Features

* Remove image upload for comments ([f8c092d](https://github.com/City-of-Helsinki/kerrokantasi/commit/f8c092d87bbd3370b2328c58c195cbdf5cd1c00f))


### Dependencies

* Bump djangorestframework from 3.17.2 to 3.18.2 ([4fca76e](https://github.com/City-of-Helsinki/kerrokantasi/commit/4fca76e458d613553ff68bc8b3beca1bf21950be))

## [2.10.14](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.13...kerrokantasi-v2.10.14) (2026-11-10)


### Dependencies

* Bump authlib from 1.7.2 to 1.9.1 ([92a9c1b](https://github.com/City-of-Helsinki/kerrokantasi/commit/92a9c1b326676842458298852b9e61cf9d130691))
* Bump django-helusers from 1.3.0 to 1.3.2 ([583976e](https://github.com/City-of-Helsinki/kerrokantasi/commit/583976e048eba7bff3219d0f009532aba8135158))
* Bump joserfc from 1.7.4 to 1.7.6 ([2d90e6d](https://github.com/City-of-Helsinki/kerrokantasi/commit/2d90e6db9f34498715e1705e190caa6f7d8ba257))
* Bump oauthlib from 4.0.0 to 4.0.1 ([162d1fe](https://github.com/City-of-Helsinki/kerrokantasi/commit/162d1febde114557372e25c140b6b3c4b78689d9))
* Bump social-auth-core from 5.2.0 to 6.2.0 ([6726ff7](https://github.com/City-of-Helsinki/kerrokantasi/commit/6726ff73a0f81c4be5c2074d394dbca714b2f184))

## [2.10.13](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.12...kerrokantasi-v2.10.13) (2026-10-26)


### Dependencies

* Bump pillow from 12.3.0 to 13.0.0 ([7c8db10](https://github.com/City-of-Helsinki/kerrokantasi/commit/7c8db10bf4735b3231763d6fb0d778aea7752876))

## [2.10.12](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.11...kerrokantasi-v2.10.12) (2026-10-23)


### Bug Fixes

* Bump uv version to 0.13.5 ([ad37258](https://github.com/City-of-Helsinki/kerrokantasi/commit/ad37258c632cb5c50381fa65dc3e3b3a68e21723))


### Dependencies

* Bump certifi to 2026.10.19 ([d44e36a](https://github.com/City-of-Helsinki/kerrokantasi/commit/d44e36aad825e81786e0510484abfdbc56ab0f7d))

## [2.10.11](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.10...kerrokantasi-v2.10.11) (2026-10-10)


### Performance Improvements

* Batch hearing report comment queries ([00389f4](https://github.com/City-of-Helsinki/kerrokantasi/commit/00389f41fa4f915157347f897e3dc9ed5646d13b))
* Prefetch comment admin translations ([ec3b514](https://github.com/City-of-Helsinki/kerrokantasi/commit/ec3b51407ca7e30527bac729b5565f7dbfe0b54c))


### Dependencies

* Bump oauthlib from 3.3.1 to 4.0.0 ([a924669](https://github.com/City-of-Helsinki/kerrokantasi/commit/a9246698d3ef58f8561b95811fdb4230b914a9b2))
* Bump pyjwt from 2.13.0 to 2.15.0 ([df6ce99](https://github.com/City-of-Helsinki/kerrokantasi/commit/df6ce9992aa83d5d16c5f8cb2d6484432d6b5b76))
* Bump urllib3 from 2.7.0 to 2.8.0 ([60d0729](https://github.com/City-of-Helsinki/kerrokantasi/commit/60d0729571ddb744956f879c88e4affd2aef264d))
* Upgrade django-helusers and social-auth-app-django ([bdc1dcc](https://github.com/City-of-Helsinki/kerrokantasi/commit/bdc1dcc8b3f462cb0780e1286e6ff6c1d9d7a0d0))
* Upgrade resilient logger and normalize audit request IDs ([1cfcbb2](https://github.com/City-of-Helsinki/kerrokantasi/commit/1cfcbb2ea1824b4de216b7b945e828c60fa5cc23))

## [2.10.10](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.9...kerrokantasi-v2.10.10) (2026-09-04)


### Dependencies

* Bump djangorestframework from 3.17.1 to 3.17.2 ([eae8c89](https://github.com/City-of-Helsinki/kerrokantasi/commit/eae8c89a03022e772d946639ea88e922cef28818))

## [2.10.9](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.8...kerrokantasi-v2.10.9) (2026-08-25)


### Bug Fixes

* Add comments explaining why methods are empty ([584232b](https://github.com/City-of-Helsinki/kerrokantasi/commit/584232bdeb78eb86749b1516faefa765229f4124))
* Add missing parameter skip_log_ids ([14f50a6](https://github.com/City-of-Helsinki/kerrokantasi/commit/14f50a6d14b23e98943d4334237ca2e96cfd0281))
* Handle GDPR dry runs explicitly ([9835b78](https://github.com/City-of-Helsinki/kerrokantasi/commit/9835b78fdeb4735dcf1b83c78daf0d26fd83c3ff))
* Ignore personal github skills directory ([5e1c86c](https://github.com/City-of-Helsinki/kerrokantasi/commit/5e1c86c90f99b05857e36859a4ca49f4d7512639))
* Quote Docker archive path ([10d90a2](https://github.com/City-of-Helsinki/kerrokantasi/commit/10d90a2c949e44a4fbb71c85559e82ea48f8133a))
* Raise command errors explicitly ([3ebaa80](https://github.com/City-of-Helsinki/kerrokantasi/commit/3ebaa80d494e8c9947241f1cdfb53e02bf6bbaf6))
* Raise configuration errors explicitly ([e70ca6f](https://github.com/City-of-Helsinki/kerrokantasi/commit/e70ca6f51d46cf5eadb4224a696ae5632780a237))
* Raise configuration errors explicitly ([a96680e](https://github.com/City-of-Helsinki/kerrokantasi/commit/a96680e2b246aaa30271684bc9a28f046c142c7b))
* Use specific section validation errors ([bc216e8](https://github.com/City-of-Helsinki/kerrokantasi/commit/bc216e88392a7aaaf181c5eecb33d2410e57376d))


### Dependencies

* Bump sqlparse from 0.5.5 to 0.6.0 ([3eb459a](https://github.com/City-of-Helsinki/kerrokantasi/commit/3eb459a31a12fd747ef11de0b86c344a7a6efbe2))


### Reverts

* Wrap hearing report documentation ([89bc390](https://github.com/City-of-Helsinki/kerrokantasi/commit/89bc39006d711ac5fc46789dd10cae95b5943178))

## [2.10.8](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.7...kerrokantasi-v2.10.8) (2026-08-19)


### Bug Fixes

* **deps:** Pin social-auth-app-django below 6.0.0 ([985b63f](https://github.com/City-of-Helsinki/kerrokantasi/commit/985b63f803dd409ebc524c4665b757735d3925c5))

## [2.10.7](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.6...kerrokantasi-v2.10.7) (2026-08-14)


### Dependencies

* Bump cryptography from 49.0.0 to 50.0.0 ([8e92354](https://github.com/City-of-Helsinki/kerrokantasi/commit/8e92354607448263cec1294bb08e242ee927d573))
* Bump django to latest 5.2.17 ([89518e9](https://github.com/City-of-Helsinki/kerrokantasi/commit/89518e931bc3dcb8bebf4d1127a3cc2984f1e15a))

## [2.10.6](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.5...kerrokantasi-v2.10.6) (2026-07-28)


### Dependencies

* Bump cryptography from 46.0.7 to 48.0.1 ([d29dfd2](https://github.com/City-of-Helsinki/kerrokantasi/commit/d29dfd2e54d50ade16b0196153d69f9c2267d49c))
* Bump django from 5.2.14 to 5.2.15 ([6053926](https://github.com/City-of-Helsinki/kerrokantasi/commit/6053926d8d21f076fb1e3c65730bdd0993fca1ae))
* Bump pillow from 12.2.0 to 12.3.0 ([edeb698](https://github.com/City-of-Helsinki/kerrokantasi/commit/edeb698b18b2ee1974a0cad4acdc8fd87d7b66d0))
* Bump pip from 26.1 to 26.1.2 ([a319267](https://github.com/City-of-Helsinki/kerrokantasi/commit/a319267bc2c013102b7607fc3fe9e14832329d58))
* Bump pyasn1 from 0.6.3 to 0.6.4 ([3d1daa1](https://github.com/City-of-Helsinki/kerrokantasi/commit/3d1daa15756db0afebbad32b81b8936d6971bd6e))
* Bump pyjwt from 2.12.0 to 2.13.0 ([4b6d65b](https://github.com/City-of-Helsinki/kerrokantasi/commit/4b6d65beeee7cc53dafb79b3f92787ed9d67b248))
* Bump setuptools from 80.9.0 to 83.0.0 ([8a8fcc8](https://github.com/City-of-Helsinki/kerrokantasi/commit/8a8fcc881de0834bfa4c90942c94630fd0d6e8e6))
* Update django-resilient-logger compatibility for v.2.3.0 ([df32b5e](https://github.com/City-of-Helsinki/kerrokantasi/commit/df32b5ecac3df9aca98b699c396c6a33ee90bb5e))
* Bump packages ([eeae82a](https://github.com/City-of-Helsinki/kerrokantasi/commit/eeae82ab900a5e262b4e52609d1e3c684ebbe3b0))
* Downgrade django-parler to v.2.3 ([5698d93](https://github.com/City-of-Helsinki/kerrokantasi/commit/5698d9381076ee8d58a1e4242d6c963b29feb90e))
* Update pre-commit tool versions ([aae60fe](https://github.com/City-of-Helsinki/kerrokantasi/commit/aae60fe7cdeceaa0ea4347d77ae55d7a69def570))

### Bug Fixes

* Replace jose with pyjwt[crypto] to remove vulnerable ecdsa
 ([9a7a930](https://github.com/City-of-Helsinki/kerrokantasi/commit/9a7a930735941dbf820c9ac53dc31a7ac8d1d985))

## [2.10.5](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.4...kerrokantasi-v2.10.5) (2026-06-03)


### Dependencies

* Bump idna from 3.11 to 3.15 ([92c82e9](https://github.com/City-of-Helsinki/kerrokantasi/commit/92c82e9826e699183531727de87cb63404795eda))
* Bump sqlparse from 0.5.3 to 0.5.4 ([71f5877](https://github.com/City-of-Helsinki/kerrokantasi/commit/71f5877f311a21232b0d030e31438e4af138a711))
* Bump urllib3 from 2.6.3 to 2.7.0 ([6e8990a](https://github.com/City-of-Helsinki/kerrokantasi/commit/6e8990a307cebde7590223811aeee921ab0dc510))

## [2.10.4](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.3...kerrokantasi-v2.10.4) (2026-05-22)


### Bug Fixes

* **hearing:** Distinguish absent project field from null in PATCH/PUT ([691f9c7](https://github.com/City-of-Helsinki/kerrokantasi/commit/691f9c7b31c466b96e306575abdcd622ffa71175))

## [2.10.3](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.2...kerrokantasi-v2.10.3) (2026-05-18)


### Performance Improvements

* **api:** Eliminate N+1 queries for poll options ([b43bf1f](https://github.com/City-of-Helsinki/kerrokantasi/commit/b43bf1fbea858202bc806c91a172181bbd27913d))
* **api:** Eliminate N+1 queries on /v1/hearing/map/ ([23e2808](https://github.com/City-of-Helsinki/kerrokantasi/commit/23e2808b786a9a8b4a900942cdd7be28c6899e2d))
* **api:** Fix N+1 query on /v1/project/ endpoint ([b490c35](https://github.com/City-of-Helsinki/kerrokantasi/commit/b490c353ccc564a0e79ef5346482ba0fca9b967a))
* **api:** Resolve N+1 query for contact persons list ([4e63c21](https://github.com/City-of-Helsinki/kerrokantasi/commit/4e63c21febbe4f4b62a6ecd2e92b2ea31d75e179))
* **hearing-report:** Eliminate N+1 queries in hearing report generation ([8768e39](https://github.com/City-of-Helsinki/kerrokantasi/commit/8768e3922a2def6a77d70c42554093e004795586))


### Dependencies

* Bump authlib from 1.6.11 to 1.6.12 ([b4981ec](https://github.com/City-of-Helsinki/kerrokantasi/commit/b4981ec71b12b9a44ba9af6f8ee2d8be8a80c27d))

## [2.10.2](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.1...kerrokantasi-v2.10.2) (2026-05-11)


### Dependencies

* Bump django from 5.2.13 to 5.2.14 ([e4958fb](https://github.com/City-of-Helsinki/kerrokantasi/commit/e4958fb2f8ffe99793cb7482d4dbedd95358a49f))
* Bump pip from 26.0 to 26.1 ([7f4fca8](https://github.com/City-of-Helsinki/kerrokantasi/commit/7f4fca849b972b35f39881f178fba1b787a45f0b))

## [2.10.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.10.0...kerrokantasi-v2.10.1) (2026-04-22)


### Dependencies

* Bump lxml from 6.0.1 to 6.1.0 ([c0edab7](https://github.com/City-of-Helsinki/kerrokantasi/commit/c0edab733ca41617774b9a768ebac1f2d6c6cc17))

## [2.10.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.9.0...kerrokantasi-v2.10.0) (2026-04-20)


### Features

* Enhance API documentation with OpenAPI schemas ([f4fce38](https://github.com/City-of-Helsinki/kerrokantasi/commit/f4fce38c29d9674d22d6d141a4ca856169fbd5dd))


### Dependencies

* Bump authlib from 1.6.9 to 1.6.11 ([cd4a1cf](https://github.com/City-of-Helsinki/kerrokantasi/commit/cd4a1cf048b3b4a5ad1223865a785b25e121640b))

## [2.9.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.7...kerrokantasi-v2.9.0) (2026-04-14)


### Features

* Use django-helsinki-health-endpoints for readiness and healthz ([972e459](https://github.com/City-of-Helsinki/kerrokantasi/commit/972e4593266755f98b6f325dbbfc0ef599bd0abc))


### Dependencies

* Bump cryptography from 46.0.5 to 46.0.6 ([d9a115a](https://github.com/City-of-Helsinki/kerrokantasi/commit/d9a115a93afa6dd20c4e03b40d29dd57aa8cab94))
* Bump cryptography from 46.0.6 to 46.0.7 ([e69ecc0](https://github.com/City-of-Helsinki/kerrokantasi/commit/e69ecc05904acc93e7c133b7910d771707847e81))
* Bump django from 5.2.12 to 5.2.13 ([77f349e](https://github.com/City-of-Helsinki/kerrokantasi/commit/77f349e99b82271749099f590aa7c791af09110c))
* Bump ecdsa from 0.19.1 to 0.19.2 ([187eca6](https://github.com/City-of-Helsinki/kerrokantasi/commit/187eca6924bb73db3d8e936ead8d8fb8d0f06915))
* Bump pillow from 12.1.1 to 12.2.0 ([2b1e5bb](https://github.com/City-of-Helsinki/kerrokantasi/commit/2b1e5bb1a71da9100cd9fe912cf59f54f6ec1b26))
* Bump pygments ([24f2ece](https://github.com/City-of-Helsinki/kerrokantasi/commit/24f2ece64aa3e22d32dc5ba5e30b218b9e0422b6))
* Bump pytest from 8.4.2 to 9.0.3 ([5cf0720](https://github.com/City-of-Helsinki/kerrokantasi/commit/5cf0720b23beb0f96bee4c896dac8e73bc7f6e04))
* Bump requests ([794e8f7](https://github.com/City-of-Helsinki/kerrokantasi/commit/794e8f7916eaca9d5bffb768a389541c656b236c))

## [2.8.7](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.6...kerrokantasi-v2.8.7) (2026-03-18)


### Dependencies

* Bump pyasn1 from 0.6.2 to 0.6.3 ([c45c4f9](https://github.com/City-of-Helsinki/kerrokantasi/commit/c45c4f98b535559122ad3f3c52fe5a81a4694740))

## [2.8.6](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.5...kerrokantasi-v2.8.6) (2026-03-17)


### Dependencies

* Bump authlib from 1.6.7 to 1.6.9 ([4fd77b1](https://github.com/City-of-Helsinki/kerrokantasi/commit/4fd77b11c243ea31b0dee754371fae805a7e3b5e))
* Bump pyjwt from 2.10.1 to 2.12.0 ([c677bec](https://github.com/City-of-Helsinki/kerrokantasi/commit/c677becab2732d77ecef0cf40da394ccdeb1874b))

## [2.8.5](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.4...kerrokantasi-v2.8.5) (2026-03-09)


### Dependencies

* Bump authlib from 1.6.6 to 1.6.7 ([3efaabe](https://github.com/City-of-Helsinki/kerrokantasi/commit/3efaabe986dee268540b247f961c4e86fc15c454))
* Bump django from 5.2.11 to 5.2.12 ([9a17c2c](https://github.com/City-of-Helsinki/kerrokantasi/commit/9a17c2cdde5309ad220400d691350db1bc8ca777))

## [2.8.4](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.3...kerrokantasi-v2.8.4) (2026-02-12)


### Dependencies

* Bump pillow from 12.0.0 to 12.1.1 ([5bc0019](https://github.com/City-of-Helsinki/kerrokantasi/commit/5bc0019a6abc4a65ff1501106f71cf90bc3ea70a))

## [2.8.3](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.2...kerrokantasi-v2.8.3) (2026-02-11)


### Dependencies

* Bump cryptography from 46.0.3 to 46.0.5 ([525fbda](https://github.com/City-of-Helsinki/kerrokantasi/commit/525fbda3d78a078baa476cd207f3c9d0d9ca3668))

## [2.8.2](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.1...kerrokantasi-v2.8.2) (2026-02-05)


### Dependencies

* Bump django from 5.2.9 to 5.2.11 ([07b3cc3](https://github.com/City-of-Helsinki/kerrokantasi/commit/07b3cc3525cd1c60bacac5733ee7f8878cc0b053))
* Bump pip from 25.3 to 26.0 ([1ebf48d](https://github.com/City-of-Helsinki/kerrokantasi/commit/1ebf48d7fb5a6e2f5db5ee77efeb37c3b0701465))

## [2.8.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.8.0...kerrokantasi-v2.8.1) (2026-01-28)


### Dependencies

* Bump pyasn1 from 0.6.1 to 0.6.2 ([a720627](https://github.com/City-of-Helsinki/kerrokantasi/commit/a72062732ec8b0e3ac26e701f959f06c7bcf7071))
* Bump wheel from 0.45.1 to 0.46.2 ([a029146](https://github.com/City-of-Helsinki/kerrokantasi/commit/a029146fb5d5d77d8946bc96d47dc6e8a111afe8))

## [2.8.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.7.2...kerrokantasi-v2.8.0) (2026-01-15)


### Features

* Allow Sentry logging for uWSGI ([7ce144b](https://github.com/City-of-Helsinki/kerrokantasi/commit/7ce144bd593541f59523424d5ba66c5ddf789c0f))
* Use separate AUDIT_LOG_ENV variable ([29648b6](https://github.com/City-of-Helsinki/kerrokantasi/commit/29648b68fb62a4c5c0cc5a23d3b5cf10f3a77b70))


### Bug Fixes

* Auto-utilize GEOS/GDAL library paths if set ([27ff889](https://github.com/City-of-Helsinki/kerrokantasi/commit/27ff88953e79334a2a0871001ac1db616f6c32e8))
* Refactor pipeline ([#591](https://github.com/City-of-Helsinki/kerrokantasi/issues/591)) ([f0cd540](https://github.com/City-of-Helsinki/kerrokantasi/commit/f0cd540cd44d840c1a8e4364b4dfdeab64395fb6))
* Remove unused npm-scripts ([aff9e45](https://github.com/City-of-Helsinki/kerrokantasi/commit/aff9e4569b90c08f0209cf9d494690293cee0ff9))


### Dependencies

* Bump authlib from 1.6.5 to 1.6.6 ([b5d9a26](https://github.com/City-of-Helsinki/kerrokantasi/commit/b5d9a2676601edc40424bfa0c1e806bbce1d45ef))
* Update urllib3 ([2cc22bc](https://github.com/City-of-Helsinki/kerrokantasi/commit/2cc22bc12290f58f5ba5040e082ba64b92c69b1e))

## [2.7.2](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.7.1...kerrokantasi-v2.7.2) (2025-12-04)


### Dependencies

* Bump django from 5.2.8 to 5.2.9 ([798bc39](https://github.com/City-of-Helsinki/kerrokantasi/commit/798bc3948cbef8fc274ef37b655b702473a609d2))

## [2.7.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.7.0...kerrokantasi-v2.7.1) (2025-11-10)


### Dependencies

* Bump django from 5.2.7 to 5.2.8 ([c248f52](https://github.com/City-of-Helsinki/kerrokantasi/commit/c248f52bb54217d9fdbcec6dcae2ce6bcc36f570))

## [2.7.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.6.0...kerrokantasi-v2.7.0) (2025-10-30)


### Features

* Adapt resilient logger for audit logs ([#567](https://github.com/City-of-Helsinki/kerrokantasi/issues/567)) ([c10e389](https://github.com/City-of-Helsinki/kerrokantasi/commit/c10e3893c8de55f34dfdcb09a54b8d8e49cd5aed))
* Change logging format to json ([#559](https://github.com/City-of-Helsinki/kerrokantasi/issues/559)) ([05421bb](https://github.com/City-of-Helsinki/kerrokantasi/commit/05421bbb6a135436c158cbb3193c2e16877f7d5e))
* Configure uwsgi for json logging ([#560](https://github.com/City-of-Helsinki/kerrokantasi/issues/560)) ([ab13745](https://github.com/City-of-Helsinki/kerrokantasi/commit/ab137457f3d72d427391e13266889b0a5e184ae2))

## [2.6.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.5.1...kerrokantasi-v2.6.0) (2025-10-29)


### Features

* Allow dynamic sentry trace ignore paths ([9fe314d](https://github.com/City-of-Helsinki/kerrokantasi/commit/9fe314d7142cbb55b03c03ecdfbd5d9b232dadc5))

## [2.5.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.5.0...kerrokantasi-v2.5.1) (2025-10-28)


### Bug Fixes

* **docker:** Mount volume to correct folder ([c32d2a0](https://github.com/City-of-Helsinki/kerrokantasi/commit/c32d2a0b4035bcc77b2a9c9d5c813692c3a9a064))
* Update uwsgi-config for Sentry ([4c6e5b4](https://github.com/City-of-Helsinki/kerrokantasi/commit/4c6e5b4c26b89270689061b185c1ad390508245b))


### Dependencies

* Bump bunch of dependencies ([cd6f5d2](https://github.com/City-of-Helsinki/kerrokantasi/commit/cd6f5d2afae09f0bfe8dd1bc908782bf4b0a16ea))
* Bump requirements ([0fb6465](https://github.com/City-of-Helsinki/kerrokantasi/commit/0fb6465b8315767a77bee7b9b451ddbbafb97061))
* **compose:** Bump postgis version ([fc2a717](https://github.com/City-of-Helsinki/kerrokantasi/commit/fc2a7176b8c71e674f3cc1a89b17aabb39a9cda1))
* Move uwsgi from Dockerfile to requirements ([5cddffe](https://github.com/City-of-Helsinki/kerrokantasi/commit/5cddffe67140bb2daeacbaaa8715b92c58b58b97))
* Remove Babel ([6588988](https://github.com/City-of-Helsinki/kerrokantasi/commit/6588988928e6562f26fbbdab7a3a94ae84de30f2))
* Remove djangoenumfields2 ([d7020e0](https://github.com/City-of-Helsinki/kerrokantasi/commit/d7020e0c84467ea0e4915c9d4e644a7591494189))
* Remove pytz ([867085f](https://github.com/City-of-Helsinki/kerrokantasi/commit/867085f61e9cd0ff85f2fe1a2dfaa5f856879a84))
* Replace django-sendfile with django-sendfile2 ([13fe7aa](https://github.com/City-of-Helsinki/kerrokantasi/commit/13fe7aad6aeb716f0c74f1aa140eb6c10986592b))
* Upgrade to django 5.2 ([7b80881](https://github.com/City-of-Helsinki/kerrokantasi/commit/7b808814cc0a9411768f31f0fca4c9971be2024d))
* Upgrade to python 3.12 ([98ccbd7](https://github.com/City-of-Helsinki/kerrokantasi/commit/98ccbd7ea739f2fe42a06c0105fe7936a0bbb02f))

## [2.5.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.4.5...kerrokantasi-v2.5.0) (2025-10-09)


### Features

* Add endpoints for liveness and readiness probes ([16708f9](https://github.com/City-of-Helsinki/kerrokantasi/commit/16708f92506e55ed1a45298d2feae77713d22bfe))
* **sentry:** Update sentry configuration ([98d37ee](https://github.com/City-of-Helsinki/kerrokantasi/commit/98d37ee610500ea6edf13cea145523edadf6b6a9))

## [2.4.5](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.4.4...kerrokantasi-v2.4.5) (2025-09-16)


### Bug Fixes

* Change TIME_ZONE from UTC to Europe/Helsinki ([37f12ad](https://github.com/City-of-Helsinki/kerrokantasi/commit/37f12ad06ea143bf5e8f3dc2c006ee82ec588fb4))


### Dependencies

* Bump django-helsinki-notification from 0.3.0 to 0.4.0 ([8aa6967](https://github.com/City-of-Helsinki/kerrokantasi/commit/8aa6967a2e32616d52a8dcecac0f3b3cd217396d))

## [2.4.4](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.4.3...kerrokantasi-v2.4.4) (2025-09-10)


### Dependencies

* Bump django from 4.2.23 to 4.2.24 ([fc2b361](https://github.com/City-of-Helsinki/kerrokantasi/commit/fc2b361638cef7dce794e5a5ab22015fbe6e94c9))

## [2.4.3](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.4.2...kerrokantasi-v2.4.3) (2025-06-13)


### Bug Fixes

* Make LOGIN_REDIRECT_URL an env var and default to /admin/ ([ac53cc9](https://github.com/City-of-Helsinki/kerrokantasi/commit/ac53cc981bedfd3e49506609521f5a3d4b0424c8))

## [2.4.2](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.4.1...kerrokantasi-v2.4.2) (2025-06-12)


### Dependencies

* Bump django from 4.2.22 to 4.2.23 ([57e0a3c](https://github.com/City-of-Helsinki/kerrokantasi/commit/57e0a3ca0ea3060aeab2a682fbf5a3f9920d9feb))
* Bump requests from 2.32.2 to 2.32.4 ([f65af19](https://github.com/City-of-Helsinki/kerrokantasi/commit/f65af19d04311e635d43d81bb6debec462c08568))

## [2.4.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.4.0...kerrokantasi-v2.4.1) (2025-06-10)


### Dependencies

* Bump django from 4.2.21 to 4.2.22 ([aeead22](https://github.com/City-of-Helsinki/kerrokantasi/commit/aeead22118a9faeb0c504de504cfae2db9851ade))

## [2.4.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.3.3...kerrokantasi-v2.4.0) (2025-06-05)


### Features

* Setting to disable password login in admin site ([0d9cf96](https://github.com/City-of-Helsinki/kerrokantasi/commit/0d9cf96405c34a98070f559f9358268025750adc))

## [2.3.3](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.3.2...kerrokantasi-v2.3.3) (2025-05-13)


### Dependencies

* Use hashable django-helsinki-notification requirement ([7f3f5c8](https://github.com/City-of-Helsinki/kerrokantasi/commit/7f3f5c84cd9818b25c18974147f56626a2ca0ae1))
* Use hashes in requirements ([36d754a](https://github.com/City-of-Helsinki/kerrokantasi/commit/36d754a606f20abaf41a0fdaef10075ce4e4fe6a))

## [2.3.2](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.3.1...kerrokantasi-v2.3.2) (2025-05-12)


### Dependencies

* Bump django from 4.2.20 to 4.2.21 ([624cad3](https://github.com/City-of-Helsinki/kerrokantasi/commit/624cad318e205d72f97f44babef09ae9c76e27cc))

## [2.3.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.3.0...kerrokantasi-v2.3.1) (2025-04-23)


### Dependencies

* Update django-helsinki-notification to v0.3.0 ([a41cb45](https://github.com/City-of-Helsinki/kerrokantasi/commit/a41cb45179b610a94d21432f50a2e79c38e25206))

## [2.3.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.2.0...kerrokantasi-v2.3.0) (2025-03-31)


### Features

* Add missing fields in HearingCreateUpdateSerializer ([64b85f4](https://github.com/City-of-Helsinki/kerrokantasi/commit/64b85f408138ebeb565e435cbfd22061e9540876))


### Dependencies

* Update django-helsinki-notification ([e0e9347](https://github.com/City-of-Helsinki/kerrokantasi/commit/e0e93471fca58fe92d2a3eb04bbfda64251cee1b))

## [2.2.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.1.1...kerrokantasi-v2.2.0) (2025-03-10)


### Features

* Add django-helsinki-notification ([d08d796](https://github.com/City-of-Helsinki/kerrokantasi/commit/d08d7962727362f2efc793a9d7fb171c462507a6))


### Dependencies

* Bump django from 4.2.18 to 4.2.20 ([c7f6170](https://github.com/City-of-Helsinki/kerrokantasi/commit/c7f61701ae2914cfb2a83571728772e4e1d77e02))
* Bump python-jose from 3.3.0 to 3.4.0 ([90857c0](https://github.com/City-of-Helsinki/kerrokantasi/commit/90857c0c7d725bd4cff458c73685dab4e2c9cdf6))

## [2.1.1](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.1.0...kerrokantasi-v2.1.1) (2025-02-19)


### Dependencies

* Bump cryptography from 43.0.1 to 44.0.1 ([6edb048](https://github.com/City-of-Helsinki/kerrokantasi/commit/6edb048fb9e052a8fcc8261b935fad5992c0669d))
* Bump django from 4.2.16 to 4.2.17 ([e735d7e](https://github.com/City-of-Helsinki/kerrokantasi/commit/e735d7e4321d0e1e13d4541a4861c82cfe487426))
* Bump django from 4.2.17 to 4.2.18 ([dc74287](https://github.com/City-of-Helsinki/kerrokantasi/commit/dc74287c65fd02720eebb616261ae3bea412ff4a))

## [2.1.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v2.0.0...kerrokantasi-v2.1.0) (2024-12-03)


### Features

* Add command for removing old user data ([9bda14b](https://github.com/City-of-Helsinki/kerrokantasi/commit/9bda14bfdf093e07b3d404bdc784125976c44581))
* Add user data removal util functions ([3e439f8](https://github.com/City-of-Helsinki/kerrokantasi/commit/3e439f8ff75ee29d2f7848d9e4a3b97c46b70428))


### Bug Fixes

* Uwsgi parameter typo ([131216f](https://github.com/City-of-Helsinki/kerrokantasi/commit/131216f6f683f898fea70658001593c168830807))

## [2.0.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v1.6.0...kerrokantasi-v2.0.0) (2024-10-29)


### ⚠ BREAKING CHANGES

* Remove convert_ckeditor_uploads command ([e129e99](https://github.com/City-of-Helsinki/kerrokantasi/commit/e129e9924ed4ef17861b5146e5a66a0323a6187f))
* Remove django-ckeditor and related views ([3c59452](https://github.com/City-of-Helsinki/kerrokantasi/commit/3c5945227de15758043b310287cad395d15d2237))

### Features

* Add application for audit logging ([64ecc66](https://github.com/City-of-Helsinki/kerrokantasi/commit/64ecc66fc4932290593a0ef6da78ed66a105e6ec))
* Add audit logging for BaseCommentViewSet ([c09d2d9](https://github.com/City-of-Helsinki/kerrokantasi/commit/c09d2d989e08e35bf4e83472206e97cfac5e1dfb))
* Add audit logging to ContactPersonViewSet ([3e4b929](https://github.com/City-of-Helsinki/kerrokantasi/commit/3e4b9293fa5e65479bd3ed867db6dac959c22c1d))
* Add audit logging to FileViewSet ([842fc05](https://github.com/City-of-Helsinki/kerrokantasi/commit/842fc0586d109383c3f5c9141ae2e29706e24130))
* Add audit logging to HearingViewSet ([49d8ac2](https://github.com/City-of-Helsinki/kerrokantasi/commit/49d8ac29f1971db8cc73019e67dc6023772093d4))
* Add audit logging to ImageViewSet ([920e80e](https://github.com/City-of-Helsinki/kerrokantasi/commit/920e80e0d7eda9a96d3e446764cdeb5609bc4cb6))
* Add audit logging to LabelViewSet ([005aa8c](https://github.com/City-of-Helsinki/kerrokantasi/commit/005aa8ca8160e82451c5aa341200466b7edaa829))
* Configure audit logging for kerrokantasi ([89aa789](https://github.com/City-of-Helsinki/kerrokantasi/commit/89aa789ef9879815ede1f70d79ffcdffc02ad1df))
* Remove convert_ckeditor_uploads command ([e129e99](https://github.com/City-of-Helsinki/kerrokantasi/commit/e129e9924ed4ef17861b5146e5a66a0323a6187f))
* Remove django-ckeditor and related views ([3c59452](https://github.com/City-of-Helsinki/kerrokantasi/commit/3c5945227de15758043b310287cad395d15d2237))


### Bug Fixes

* Missing filter in ProjectPhaseSerializer.get_has_hearings ([7d2e515](https://github.com/City-of-Helsinki/kerrokantasi/commit/7d2e515b200f11838ad88f1b500b45c477123b70))


### Performance Improvements

* Apply sufficient prefetching in HearingViewSet ([13701fd](https://github.com/City-of-Helsinki/kerrokantasi/commit/13701fd7c2ccdb1e6f40ec4c39d28a04f5a56772))
* Cache hearing for SectionViewSet and prefetch translations ([a958fd9](https://github.com/City-of-Helsinki/kerrokantasi/commit/a958fd9163131a9699813a098b99f6f4ed06ebbe))
* Optimize TranslatableSerializer translations access via cache ([e37ed03](https://github.com/City-of-Helsinki/kerrokantasi/commit/e37ed03c60360145de48e3935444b226f81166ca))
* Prefetch translations in FileViewSet ([724e915](https://github.com/City-of-Helsinki/kerrokantasi/commit/724e9155d004bc105d08e92e11258f60d82ba582))
* Prefetch translations in LabelViewSet ([57b858a](https://github.com/City-of-Helsinki/kerrokantasi/commit/57b858a98a56a1586469d40624b5eefa1f12e620))
* Use prefetched results in  ProjectPhaseSerializer.get_has_hearings ([09f1e60](https://github.com/City-of-Helsinki/kerrokantasi/commit/09f1e60d0c3ff6467acbdcfa1fd741ee2522071f))
* Use prefetched results in ProjectPhaseSerializer.get_hearings ([bb63c06](https://github.com/City-of-Helsinki/kerrokantasi/commit/bb63c068851b573af5f0c2dd4b810efc72385092))


### Dependencies

* Sync pre-commit and development requirements ([c3a8d00](https://github.com/City-of-Helsinki/kerrokantasi/commit/c3a8d0057f3993af062506529b0d77a3c228c839))
* Upgrade dependencies ([ceaa041](https://github.com/City-of-Helsinki/kerrokantasi/commit/ceaa04174d5b455c591b1f811cce65b1dce8070b))


### Documentation

* **readme:** Update isort url ([0490fbf](https://github.com/City-of-Helsinki/kerrokantasi/commit/0490fbf150c8d2413b809a3f775ef6601ab9b25e))


### Build
* Upgrade python to version 3.9 ([62e957](https://github.com/City-of-Helsinki/kerrokantasi/pull/520/commits/62e95786728acf6aed72128b47fac1c800d19179))

## [1.6.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v1.5.0...kerrokantasi-v1.6.0) (2024-08-13)


### Features

* Add admin in organizations field in user admin ([4762dda](https://github.com/City-of-Helsinki/kerrokantasi/commit/4762dda64ddb128cdaad1a71bbf73e593d45942a))


### Bug Fixes

* Hide geojson data from deleted comments ([0867749](https://github.com/City-of-Helsinki/kerrokantasi/commit/086774909b472faf3b043e03b7a18d51d117315c))


### Dependencies

* Add pytest-factoryboy ([ea9c394](https://github.com/City-of-Helsinki/kerrokantasi/commit/ea9c394be5aa5444dee07b14528856d25fdc8220))

## [1.5.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v1.4.0...kerrokantasi-v1.5.0) (2024-05-28)


### Features

* **hearing:** Remove next_closing filter ([5c2f1c0](https://github.com/City-of-Helsinki/kerrokantasi/commit/5c2f1c02796f06b4a95c9635cbe640dcba0ad2ab))


### Bug Fixes

* **hearing:** Change following filter to boolean ([6a42bdb](https://github.com/City-of-Helsinki/kerrokantasi/commit/6a42bdb7b4f880cc1cd56e67804622b612f741e5))
* **hearing:** Count hearings that open exactly at request time as open ([92ad624](https://github.com/City-of-Helsinki/kerrokantasi/commit/92ad62421a9f618bae651bfe0e3e7cc446d5a51f))
* **hearing:** Ignore created_by filter with unauthenticated users ([788edca](https://github.com/City-of-Helsinki/kerrokantasi/commit/788edca81c340940ffb3ee3e7ed3c8e378f523ae))
* **hearing:** Ignore following filter with unauthenticated users ([a924bb4](https://github.com/City-of-Helsinki/kerrokantasi/commit/a924bb4f7840d5daf0ea647bd79a6cf0e6bb91b5))
* **hearing:** Make open filter timezone aware ([84b3084](https://github.com/City-of-Helsinki/kerrokantasi/commit/84b30848712d39516dae586a0a22255645c0062b))


### Performance Improvements

* **hearing:** Optimize open filter ([de0b166](https://github.com/City-of-Helsinki/kerrokantasi/commit/de0b1668e5f5475e25e7613a959d40b1589ab837))


### Dependencies

* Update dependencies ([6f2ae5c](https://github.com/City-of-Helsinki/kerrokantasi/commit/6f2ae5c86696446cab2d8d956b4ae841852d2eeb))

## [1.4.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v1.3.0...kerrokantasi-v1.4.0) (2024-05-07)


### Features

* Create images/files by reference, remove copy logic ([e7117b8](https://github.com/City-of-Helsinki/kerrokantasi/commit/e7117b81bed4611da7091bf658e8e9ced03f657d))


### Bug Fixes

* Copy files in copy_hearing function ([7949619](https://github.com/City-of-Helsinki/kerrokantasi/commit/7949619ba241635114f3af0059a569700d55d39d))
* Return None in get_url if instance has no pk ([54f468d](https://github.com/City-of-Helsinki/kerrokantasi/commit/54f468dcdcdbb452c194d115181a39e0229e0eca))


### Dependencies

* Upgrade django to 4.2 ([474f68c](https://github.com/City-of-Helsinki/kerrokantasi/commit/474f68c42fb8eed1a7b39749ff7759254fb52341))

## [1.3.0](https://github.com/City-of-Helsinki/kerrokantasi/compare/kerrokantasi-v1.2.0...kerrokantasi-v1.3.0) (2024-03-25)


### Features

* Add util function to get model instances translations ([dd1b721](https://github.com/City-of-Helsinki/kerrokantasi/commit/dd1b72126a9d45ca6834ebecffa15c097158d815))
* **gdpr:** Add field translations to gdpr get return data ([dea0395](https://github.com/City-of-Helsinki/kerrokantasi/commit/dea0395978b60533afe80193a27f7435b24c40fe))
* **gdpr:** Add poll text to poll answers ([7c6b3b9](https://github.com/City-of-Helsinki/kerrokantasi/commit/7c6b3b9579982aff426581a76955b73054d451d7))


### Bug Fixes

* Gdpr get user data test fix ([11882ad](https://github.com/City-of-Helsinki/kerrokantasi/commit/11882ad382ecc0722b21320746630116e8773ce3))
