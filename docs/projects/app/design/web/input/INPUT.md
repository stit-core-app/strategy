---
stage: mockup
project: app
surface: web
route: app
units:
- element
- fajly-karty
- holst
- karty-v-proekte
- obuchenie-i-baza
- spisok-pravok
built_by: canvas_input
acceptance_widths:
- 2560
- 1920
- 1440
- 1280
demo_anchor: '2026-12-03'
check:
  error: 1
  warning: 21
  hint: 5
files:
  ACCEPTANCE.md: sha256:cabcdb0f286a7fb5fe4fc703f56faec7e86d35b8a725fe36baaf851f923973ad
  assets.md: sha256:aac935bc8922ba05cce43feed2659c6bee2f79aa8ac936612a7a2cae30833eaa
  brief.yaml: sha256:64162533e1b966efea9e91d0d3240ad8b6c6d1d138b95685e2eade718ae5e742
  contract.md: sha256:064c51860fba091b2ac2aaf716b2059bf100a77962251ca930752312ebe8cea1
  copy.md: sha256:38a749873f6e0c551e4d32e364cdf882394473f73355f857c8c5837a95ccdf08
  demo-data.json: sha256:96ae8bae5a093c14270121a13159dfa66b1c6b02c29cda33d0ff25bbc965ed6b
  refs.md: sha256:ef809d0c87a3bb02baae57d9a75b6ba63c7182fb5949f1acd500e9944d39d03e
manifest: sha256:6b73cc6451dfcfb4a7828e879475f5609f16cc756bc9540726b92060e4c48d49
---
# Вход холста — `web` (web · app), этап `mockup`

Производный файл: вход собирает `scripts/project/canvas_input.py build app web --stage mockup --screen element,fajly-karty,holst,karty-v-proekte,obuchenie-i-baza,spisok-pravok` из источников ниже; руками вход не правится — изменился источник, вход пересобирается. Исполнитель читает файлы этой папки и источники из таблицы по их путям: копий источников во входе нет.

Партия входа: element, fajly-karty, holst, karty-v-proekte, obuchenie-i-baza, spisok-pravok — остальные единицы в «Пробелах».

Ширины приёмки: 2560, 1920, 1440, 1280 — набор проекта, строка «Ширины приёмки» раздела «Условия холста» ARTIFACTS.md.

## Источники

| документ | путь | статус | отпечаток |
|---|---|---|---|
| action | `docs/projects/app/action.md` | — | `sha256:4b0058587d79db0afb91a7dcdf39c8c0c77f44b74a9d9e231647d526d7586cf6` |
| capability | `docs/projects/app/capability/web.md` | — | `sha256:d045cf9f7988369925bc05a0ad586c125faf35dece79f321633a0cc92cd7be47` |
| artifacts | `docs/projects/app/design/ARTIFACTS.md` | — | `sha256:92f189b90b17aa5936050b7e7a9ac0085518671e76844d96853c917f425aa65d` |
| design-md | `docs/projects/app/design/DESIGN.md` | — | `sha256:c7028f6eb9c2b43c9c41bb9f7eb9f67c7541742a1f13d6fba8bdef35114ca5cb` |
| ds-project | `docs/projects/app/design/_design-system/project` | — | `sha256:b64cfdb06e525b0b1c9618eada1224e6b07618ab124da03ea508cf76d99205e2` |
| app-brief | `docs/projects/app/design/app-brief.yaml` | proposed | `sha256:8890cfc74f927332eba655d442f7b2ab03811833d5ebc20264c31ecf963ca2ef` |
| brand | `docs/projects/app/design/brand.yaml` | draft | `sha256:6558f15250103a6cb4f1ae6452761086efd8f7731b28f8f18601e96dfd2bba20` |
| tokens-css | `docs/projects/app/design/system.tokens.css` | — | `sha256:4f405a6e0804a6d2eebcf4c6e13ac6502518f4bf17cc25e77208545e53cbd00e` |
| tokens | `docs/projects/app/design/system.tokens.json` | — | `sha256:b9c5080f2e8246b96c9a9e7663f7885e20cca3546715d9110f9cc99e5e914356` |
| system | `docs/projects/app/design/system.yaml` | proposed | `sha256:e1c62ecd21da9b09517a36768eee96a70b8411bfdde079963c37b2cc51f3c4c0` |
| ia | `docs/projects/app/interface/web/ia.yaml` | draft | `sha256:d9f225d26895559c16db3e8b0236144d837a112a62aa37c0dd54f1ff71ce9107` |
| story-map | `docs/projects/app/interface/web/story-map.yaml` | draft | `sha256:8d0760788c9b483cec8477b0a816c3459cb7ed0e7e2e20144dee41e5bfb62a2a` |
| object | `docs/projects/app/object.md` | — | `sha256:b328d1c7aad429922a5ed760b0e127ce9fd2b536b662ffb3c4b2d68c3f1f7168` |
| screens | `docs/projects/app/screens/web/blocks/blok-pod-tochkoj/index.md` | draft | `sha256:0775f5b27e085ed1111a8dac57ac942ce35813292a2a34fa3315d2bc0046e126` |
| screens | `docs/projects/app/screens/web/blocks/dvizhenie-po-karte/index.md` | draft | `sha256:09b1f3f804dded148b350be71f7b5f2f2fd3a4fb24f32b6609f2d16579646d44` |
| screens | `docs/projects/app/screens/web/blocks/fajly-v-strategii/index.md` | draft | `sha256:739b3762dcb4c7552e9382b94c3dd932304ee288a97c421853764d6bf52c4774` |
| screens | `docs/projects/app/screens/web/blocks/istoriya-pravok/index.md` | draft | `sha256:c0e24c4a7f318ef98fcb630748d9d35d4dfb96ac01cfaa337e10f758a2ee60b3` |
| screens | `docs/projects/app/screens/web/blocks/karta-processa/index.md` | draft | `sha256:3aeb472a4b64a6821b1cfdb94daee65b7a5d4e2a258f65f0a590ee8157ccb550` |
| screens | `docs/projects/app/screens/web/blocks/karty-proekta/index.md` | draft | `sha256:36f7ad7df03e9a5b4ab07c3cf08e0dc265f702d302360ae808c3920af12d532d` |
| screens | `docs/projects/app/screens/web/blocks/kommentarii-elementa/index.md` | draft | `sha256:f144106c053b01cc3cfce5ff6285022b94bb76653b89a9f6caefa49887bbc6bf` |
| screens | `docs/projects/app/screens/web/blocks/metki/index.md` | draft | `sha256:1d3fb151a93a1e141143e6b348dd2faf298a6e33494ec8d4ea069bac6fc5aa35` |
| screens | `docs/projects/app/screens/web/blocks/nakhodki-i-probely/index.md` | draft | `sha256:d30553402680ca73bec892d23ce591a7de4cb491b57511a91f6abf65cdee566b` |
| screens | `docs/projects/app/screens/web/blocks/obuchenie-metodu/index.md` | draft | `sha256:33db9312d25d7551fb96e318f406f0dfdd2ccd6987f24d83ba66db3664845c30` |
| screens | `docs/projects/app/screens/web/blocks/otvet-na-nakhodku/index.md` | draft | `sha256:6d387d7d6960ad1269f04cb63afd987bcb22b691685a998a802064a78bac378f` |
| screens | `docs/projects/app/screens/web/blocks/podgotovka-vstrechi/index.md` | draft | `sha256:90c893c28c55f776763c55f27143881d789726e1f60ea401cea3c378db1143bd` |
| screens | `docs/projects/app/screens/web/blocks/podgotovki-karty/index.md` | draft | `sha256:9104ce3c55b06055cb4c21342f1c3af3006f4ca88541370c7045bdc9f462b368` |
| screens | `docs/projects/app/screens/web/blocks/podrobnosti-elementa/index.md` | draft | `sha256:7910f35310b202fdf2ff267b24cd08097399de601ba0b951c9522b834716a9e6` |
| screens | `docs/projects/app/screens/web/blocks/polnota-karty/index.md` | draft | `sha256:3e83d0a338b954830e54ea5fe6dd33e1b5bdc579d87e08103447aee68c45e759` |
| screens | `docs/projects/app/screens/web/blocks/pravka-karty/index.md` | draft | `sha256:490decd315d7ff924f59cbbc41d352897b645c29a251170e43f631ee5847bdd7` |
| screens | `docs/projects/app/screens/web/blocks/pravki-agenta/index.md` | draft | `sha256:5bb6a0229134e14c031c1df38cc146a81dbb48631116e91e992861165e685d14` |
| screens | `docs/projects/app/screens/web/blocks/proekty-zakazchikov/index.md` | draft | `sha256:aedb0cb240d590d397a2fb6e9dcec987be27630a5523b4eb6f31273afb2733a5` |
| screens | `docs/projects/app/screens/web/blocks/stolknovenie-pravok/index.md` | draft | `sha256:3e36b206c710ef158527f5365fbcda18c39a6761a3de097e1b250a50982077ff` |
| screens | `docs/projects/app/screens/web/blocks/svyazi-s-metodami/index.md` | draft | `sha256:620016eefbc53d5e1a0bf16fe60205490d34812619c10adb4a8c3bc22132ab5b` |
| screens | `docs/projects/app/screens/web/blocks/versiya-karty/index.md` | draft | `sha256:645c6c9ca0143020080df53750d8f5bf7da399ee65c68031eed0d510c87dbf96` |
| screens | `docs/projects/app/screens/web/blocks/vygruzki-karty/index.md` | draft | `sha256:8c31f83bded81f75e158c0932c0080f0bba02e2b808c447b62ab4d14026b0bf6` |
| screens | `docs/projects/app/screens/web/map.md` | draft | `sha256:e19949f54b4616d99a2b5adfce148ba6b484162688344e9f457e621226d4cafc` |
| screens | `docs/projects/app/screens/web/screens` | — | `sha256:4aaeee1b7214de4bb2e3010ee44ed4e62c78856fe72f360761c459850b72f13b` |
| screens | `docs/projects/app/screens/web/screens/element/index.md` | draft | `sha256:e002291be7942fda6046f6c5cceaf3c18ff0fd4bf061a98fd07f18f4e270f1c3` |
| screens | `docs/projects/app/screens/web/screens/fajly-karty/index.md` | draft | `sha256:f34cf82476ed7a8b9cc5a6a1102237517ea807d01f29bc4696f7700ccbd40393` |
| screens | `docs/projects/app/screens/web/screens/holst/index.md` | draft | `sha256:a6961cd0310a24238d9e5eea73f76a1ed6e347c7da6d482c1f5ba9475f481953` |
| screens | `docs/projects/app/screens/web/screens/karty-v-proekte/index.md` | draft | `sha256:c98bfb4a676f05d7d018b8e4ce0612047af2f6bfbf790d2b4b7746218c8353c5` |
| screens | `docs/projects/app/screens/web/screens/obuchenie-i-baza/index.md` | draft | `sha256:2169a9360b47d89eccaed3357ba4c18c1a09349e69669e62ebba93313b3a530b` |
| screens | `docs/projects/app/screens/web/screens/spisok-pravok/index.md` | draft | `sha256:5ce2df3c2c0d3f4266e994e5d7f283ae9d8659a3d4f30b2b91366cbb2f6af3d8` |
| screens | `docs/projects/app/screens/web/shells/osnovnoj/index.md` | draft | `sha256:84e703d104446aac1aebc6c20a40c6f6715c276fcdf9ba8c70839cba07e0facd` |
| screens | `docs/projects/app/screens/web/shells/polotno/index.md` | draft | `sha256:27da9ebbc810fc20cbf68ea2e8cca715668f1440843ffe41cf4f9a726ecf52a3` |
| screens | `docs/projects/app/screens/web/texts.md` | — | `sha256:a7cd360ff9f6f2e8b0e2e8d7d896f944c96be718097c7cb844cdbe838588055a` |
| user | `docs/projects/app/user.md` | — | `sha256:76df65da5f67246a5d13f436868b74dfcb4f2bbd4e8dc0e53726fce0d0141aa7` |
| vision | `docs/projects/app/vision.md` | draft | `sha256:70a83ba0608db7163a40bd73779d8616e4d4f4eae5be3cc509d4e0b70ac2c3ca` |
| voice-product | `docs/projects/app/voice.product.yaml` | draft | `sha256:4506285c5af710bf43d54f4e3b2443a747fe6315e974ee123a598d8b4427f3d9` |
| acceptance-criteria | `kb/common/acceptance-criteria.yaml` | база | `sha256:a889792f43d90332f785af1511f323b6f32b99918173cf342717aac4162346fd` |
| acceptance-widths | `kb/common/acceptance-widths.yaml` | база | `sha256:d4526b119a7da5391670c82cbd16e7458455c5fd7b84cf72c11bb0add78a2d7c` |
| components | `kb/common/components.yaml` | база | `sha256:f343a9a53a00a0c05bea833c9b90d4ab4e582a08a6d80ecbfc3e4a710cac6e66` |
| tells | `kb/common/tells.yaml` | база | `sha256:492abdd45c3de10f3a717a2ad8046fa3ff43b8e7ea6c287abc068cbabb7056a9` |
| 04-dark-patterns-and-ethics | `kb/ux/06-feedback-states-motion/04-dark-patterns-and-ethics.md` | база | `sha256:5f7a47bffe9d873b2c5d80f721af6a87d199ea306b193e8f37a0938cd82747f4` |
| screen-states | `kb/ux/06-feedback-states-motion/screen-states.yaml` | база | `sha256:9410eac88fa3489e8fda4ff3c9626819d360bede542567c1e24107c0d11ec0da` |
| 06-banned-words-and-patterns | `kb/ux/07-ux-writing/06-banned-words-and-patterns.md` | база | `sha256:ee35b9a3e32a1fddae3887b4b99480b1141727a3452dbba7f7adce02b02481f1` |
| 04-constraints-prompts-and-checks | `kb/ux/11-ai-generated-ui/04-constraints-prompts-and-checks.md` | база | `sha256:89003a3342ac3fa8a47ec44b816d38313662a8ceba9a2c1e908d9bc672b6bfec` |

## Файлы входа

| файл | что |
|---|---|
| `ACCEPTANCE.md` | критерии приёмки по роду и уровню, у пункта — где он проверяется |
| `assets.md` | ассеты поверхности: строка на файл |
| `brief.yaml` | бриф холста — поля cd 06/01 §7 по картам x-canvas-map; он же стикер брифа на холсте |
| `contract.md` | контракт генерации экранов: десять разделов ux 11/04 §7.3 и раздел на экран |
| `copy.md` | строки texts.md статуса этапа, остальные — заглушкой |
| `demo-data.json` | демо-набор: записи example: true, объёмы коллекций, крайние случаи |
| `refs.md` | референсы исполнителю: роль, брать, не брать, значения |

## Going with

- Условия холста — умолчания формы ARTIFACTS.md: макет с прототипом пути главного действия, вариантов 1, раундов на экран 3, приёмы вне холста — запись и живая страница (строки поверхности в «Условиях холста» нет)

## Пробелы

- вне партии: ne-najdeno (draft), podgotovka-k-vstreche (draft), versiya-i-vygruzka (draft), vse-proekty (draft) — во входе этих экранов нет; их вход — build --screen <id>
- ассетов поверхности нет (манифеста design/<surface>/assets/manifest.yaml нет): иллюстраций мест во входе нет — пустое состояние без иллюстрации или заглушка
- ДС не утверждена или карты решений нет: облик макета — из неутверждённой ДС, решение — за заказчиком

## Итог проверки

1 error · 21 warning · 5 hint — этап не публикуется, пока ошибки не закрыты; предупреждения — доклад заказчику, решает он.

Блок PRE ux 12/02 §2: незаполненных пунктов 18 — доклад заказчику, пункт закрывает исполнитель слоя проекта: PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `fajly-v-strategii` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karty-proekta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `obuchenie-metodu` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) и ещё 10

| тяжесть | правило | где | что |
|---|---|---|---|
| error | R-MAT-012 | input demo-data.json | проверка входа: остаток шаблона «{{when}}» в demo-data.json — поле источника не заполнено |
| warning | R-MAT-012 | art-direction art-direction#/moodboard/1 | проверка входа: у референса 4 нет: значения |
| warning | R-MAT-012 | art-direction art-direction#/moodboard/4 | проверка входа: у референса 5 нет: значения |
| warning | R-MAT-012 | design-system system | проверка входа: ДС не утверждена (proposed) — макет рисуется из утверждённой ДС |
| warning | R-MAT-011 | block blok-pod-tochkoj#/collection/volume | PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block fajly-v-strategii#/collection/volume | PRE-14: у коллекции блока `fajly-v-strategii` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block istoriya-pravok#/collection/volume | PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block karta-processa#/collection/volume | PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block karty-proekta#/collection/volume | PRE-14: у коллекции блока `karty-proekta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block kommentarii-elementa#/collection/volume | PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block nakhodki-i-probely#/collection/volume | PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block obuchenie-metodu#/collection/volume | PRE-14: у коллекции блока `obuchenie-metodu` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block podgotovki-karty#/collection/volume | PRE-14: у коллекции блока `podgotovki-karty` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block podrobnosti-elementa#/collection/volume | PRE-14: у коллекции блока `podrobnosti-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block pravki-agenta#/collection/volume | PRE-14: у коллекции блока `pravki-agenta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block svyazi-s-metodami#/collection/volume | PRE-14: у коллекции блока `svyazi-s-metodami` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | screen element | второй вход: экран `element` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen fajly-karty | второй вход: экран `fajly-karty` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen holst | второй вход: экран `holst` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen karty-v-proekte | второй вход: экран `karty-v-proekte` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen obuchenie-i-baza | второй вход: экран `obuchenie-i-baza` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen spisok-pravok | второй вход: экран `spisok-pravok` — draft: вход холста кабинета собирается на stable-экранах |
| hint | R-DEBT-002 | object object#change/examples | у объекта `change` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#comment/examples | у объекта `comment` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#hint/examples | у объекта `hint` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#mark/examples | у объекта `mark` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#material/examples | у объекта `material` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
