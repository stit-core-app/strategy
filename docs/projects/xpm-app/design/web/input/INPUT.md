---
stage: mockup
project: xpm-app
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
demo_anchor: '2026-11-30'
check:
  error: 0
  warning: 20
  hint: 5
files:
  ACCEPTANCE.md: sha256:91a551104c14502b704db12c67186e07a099119aed4c22d01bb44c548feb47c9
  assets.md: sha256:aac935bc8922ba05cce43feed2659c6bee2f79aa8ac936612a7a2cae30833eaa
  brief.yaml: sha256:b8459c67d27ae85cb0281b455bdac45c4e0f89023d5538d7d08b136e169bb696
  contract.md: sha256:5ea77d6c7be9c9de7d926de6f9fa9c2791fe80084c8f4a396350fea336cd06b5
  copy.md: sha256:2b4f278c763a09d0695fd5e6ea1031e30c2393552b3ef84627811a451fe16243
  demo-data.json: sha256:14f978bd3b8948a3b046b091a5ef0789388d35c34ad215768e923fde87e1c953
  refs.md: sha256:ef809d0c87a3bb02baae57d9a75b6ba63c7182fb5949f1acd500e9944d39d03e
manifest: sha256:85f42d61dcc8021c143c9ff4d0a9916af1575c429e0a397bf16a47d9b9b0bcfc
---
# Вход холста — `web` (web · app), этап `mockup`

Производный файл: вход собирает `scripts/project/canvas_input.py build xpm-app web --stage mockup --screen element,fajly-karty,holst,karty-v-proekte,obuchenie-i-baza,spisok-pravok` из источников ниже; руками вход не правится — изменился источник, вход пересобирается. Исполнитель читает файлы этой папки и источники из таблицы по их путям: копий источников во входе нет.

Партия входа: element, fajly-karty, holst, karty-v-proekte, obuchenie-i-baza, spisok-pravok — остальные единицы в «Пробелах».

Ширины приёмки: 2560, 1920, 1440, 1280 — набор проекта, строка «Ширины приёмки» раздела «Условия холста» ARTIFACTS.md.

## Источники

| документ | путь | статус | отпечаток |
|---|---|---|---|
| action | `docs/projects/xpm-app/action.md` | — | `sha256:88d698181f4dd29ddd53a60f9f1abf6e8c0b06600bb3677d4d0275de6693b6f4` |
| capability | `docs/projects/xpm-app/capability/web.md` | — | `sha256:b2ae8a4e919940581a789828cd6675ad1953b7f9e00c0ba161edbfb5bfe07640` |
| artifacts | `docs/projects/xpm-app/design/ARTIFACTS.md` | — | `sha256:3a5621b4a782a78f6d7933843f93e0c3d8f334defff7dfbcb0184aade757bbbb` |
| design-md | `docs/projects/xpm-app/design/DESIGN.md` | — | `sha256:1c3cd1ba536d3bc0358a70b46cf3268cde7fb19548daf9bfbf1fd54524d68d25` |
| ds-project | `docs/projects/xpm-app/design/_design-system/project` | — | `sha256:ccc94973104e184ebc17615ff594a75808becbadbecfab75e79b65d9ee814ee7` |
| app-brief | `docs/projects/xpm-app/design/app-brief.yaml` | proposed | `sha256:6303a407a16745f8f68c6a142befd150076bc82a5e12538d852f36e58f169dff` |
| brand | `docs/projects/xpm-app/design/brand.yaml` | draft | `sha256:3e91210fb2ff697d2d441ea3b5cde93bd686c6700d50b940c2b94af54a213e4b` |
| tokens-css | `docs/projects/xpm-app/design/system.tokens.css` | — | `sha256:5be200f5e05775b9c85ab5eccbcdc1255cb39b4bda87de5bbe62923d24ee046b` |
| tokens | `docs/projects/xpm-app/design/system.tokens.json` | — | `sha256:a80a0a018d30d27766552852530aa31c5714eb9ff93f1d866e72b24c29929351` |
| system | `docs/projects/xpm-app/design/system.yaml` | proposed | `sha256:fed82ee77a4b04d87bc1df39c82eb86ad3a3b7c90f1e7f63d3d661b8d5d2d471` |
| ia | `docs/projects/xpm-app/interface/web/ia.yaml` | draft | `sha256:f7d206fd03e7c438d2d472679ea28fb0ff5e5977581ecd8d69827c6828959ab7` |
| story-map | `docs/projects/xpm-app/interface/web/story-map.yaml` | draft | `sha256:5b90d833e3a2a22978f3ed9408b2e01a1f74a714023f7d6eb1bb34f251b9aa13` |
| object | `docs/projects/xpm-app/object.md` | — | `sha256:33d2bafb6928d8ac2698dea12b75689d47d625246bb91dac97422447ee713e99` |
| screens | `docs/projects/xpm-app/screens/web/blocks/blok-pod-tochkoj/index.md` | draft | `sha256:0b45ede656b63bbdfac0f47257275212b5c7687cebee2f3e4cd8685d8db7ebaf` |
| screens | `docs/projects/xpm-app/screens/web/blocks/dvizhenie-po-karte/index.md` | draft | `sha256:61c96c7e5462f0028de8e95f2d1303c5f464f2382c74fd88a921af9ce957a9f2` |
| screens | `docs/projects/xpm-app/screens/web/blocks/istoriya-pravok/index.md` | draft | `sha256:c0e24c4a7f318ef98fcb630748d9d35d4dfb96ac01cfaa337e10f758a2ee60b3` |
| screens | `docs/projects/xpm-app/screens/web/blocks/karta-processa/index.md` | draft | `sha256:569bbf9adb795c226eb029f502c01647565305986212263a8d4bf14bf3f57d53` |
| screens | `docs/projects/xpm-app/screens/web/blocks/karty-proekta/index.md` | draft | `sha256:c2b1b612196b90fa747c71bd69bedc4f19dd824a0d7a851ba3bd44c1a81e49d1` |
| screens | `docs/projects/xpm-app/screens/web/blocks/kommentarii-elementa/index.md` | draft | `sha256:e40b010cf8094d44c262de456e73edc8c0c5ea120804fc735ba3ae939873e264` |
| screens | `docs/projects/xpm-app/screens/web/blocks/metki/index.md` | draft | `sha256:1d3fb151a93a1e141143e6b348dd2faf298a6e33494ec8d4ea069bac6fc5aa35` |
| screens | `docs/projects/xpm-app/screens/web/blocks/nakhodki-i-probely/index.md` | draft | `sha256:6ef791d3fb2c899fecadb71bacc6936280280055941e4a6b83dfda0663dfff33` |
| screens | `docs/projects/xpm-app/screens/web/blocks/obuchenie-metodu/index.md` | draft | `sha256:2bf4a347146ca86b61f03985076bfb64d27d6a13e9e094e632ea9a735a3a26c2` |
| screens | `docs/projects/xpm-app/screens/web/blocks/otvet-na-nakhodku/index.md` | draft | `sha256:add1eacd6d0992890475d298c66c897209369c3707e17372c32916e044d8da55` |
| screens | `docs/projects/xpm-app/screens/web/blocks/podgotovka-vstrechi/index.md` | draft | `sha256:90c893c28c55f776763c55f27143881d789726e1f60ea401cea3c378db1143bd` |
| screens | `docs/projects/xpm-app/screens/web/blocks/podgotovki-karty/index.md` | draft | `sha256:41ca89d376e744079710407c4c6b0e0934335a8ebd27a73444378e67c9b8be82` |
| screens | `docs/projects/xpm-app/screens/web/blocks/podrobnosti-elementa/index.md` | draft | `sha256:912a9f915f7ac24f7d8854a8e2a59dc73638e18082353c921d2e9dbb539edb4e` |
| screens | `docs/projects/xpm-app/screens/web/blocks/polnota-karty/index.md` | draft | `sha256:3e83d0a338b954830e54ea5fe6dd33e1b5bdc579d87e08103447aee68c45e759` |
| screens | `docs/projects/xpm-app/screens/web/blocks/pravka-karty/index.md` | draft | `sha256:3b5c9561c2207827fd77290c2fa48957e68d2bc41add9689a934b8f346817bd9` |
| screens | `docs/projects/xpm-app/screens/web/blocks/pravki-agenta/index.md` | draft | `sha256:5bb6a0229134e14c031c1df38cc146a81dbb48631116e91e992861165e685d14` |
| screens | `docs/projects/xpm-app/screens/web/blocks/proekty-zakazchikov/index.md` | draft | `sha256:76d5c93dd655b88f63597875b39c3f52fa340fbfffde18a1eaf5e7a671692a21` |
| screens | `docs/projects/xpm-app/screens/web/blocks/stolknovenie-pravok/index.md` | draft | `sha256:3e36b206c710ef158527f5365fbcda18c39a6761a3de097e1b250a50982077ff` |
| screens | `docs/projects/xpm-app/screens/web/blocks/svyazi-s-metodami/index.md` | draft | `sha256:620016eefbc53d5e1a0bf16fe60205490d34812619c10adb4a8c3bc22132ab5b` |
| screens | `docs/projects/xpm-app/screens/web/blocks/versiya-karty/index.md` | draft | `sha256:a19e6615c17ad762b382793b39d669707ef4c51e8d56abf500f46f4d96d5817e` |
| screens | `docs/projects/xpm-app/screens/web/blocks/vygruzki-karty/index.md` | draft | `sha256:115ac2e1a5af932d9c3af49e5cc59d25ea4fd66121c980727f795489be3db1b2` |
| screens | `docs/projects/xpm-app/screens/web/map.md` | draft | `sha256:be6ba786c7b9df3868d240df3c4698e94deeafb4b63e6841f1f615cbad96ec0b` |
| screens | `docs/projects/xpm-app/screens/web/screens` | — | `sha256:495ae6d77e914fc33eb5bb1bf1fa31e6500050815cc66dcb312cd5b61f7f46eb` |
| screens | `docs/projects/xpm-app/screens/web/screens/element/index.md` | draft | `sha256:5fdd07f18b2dc44f0dcb99ec1bf3dad84f4b66171d8aaa8c0b40859ede667afc` |
| screens | `docs/projects/xpm-app/screens/web/screens/fajly-karty/index.md` | draft | `sha256:c922a424e6ddcba06766e4b9f9ca303ba97d42d608f3c2bb1478b0a112abc10f` |
| screens | `docs/projects/xpm-app/screens/web/screens/holst/index.md` | draft | `sha256:a45621eb25fe3c4f2048fce43fd37ce416f7e349c59b1b0670d8043c460fae19` |
| screens | `docs/projects/xpm-app/screens/web/screens/karty-v-proekte/index.md` | draft | `sha256:93b898bd884206c7e0ad3a73e2fc062adfa9153331c49590b46bef2e03842078` |
| screens | `docs/projects/xpm-app/screens/web/screens/obuchenie-i-baza/index.md` | draft | `sha256:9cd55f7ba330fe815bf1c295016441bbc9701a1326e7188bd977acd441d68b68` |
| screens | `docs/projects/xpm-app/screens/web/screens/spisok-pravok/index.md` | draft | `sha256:fedb43fc93f0d9e66c8df346492bfafb453959071bab93049192cf5e83ec45bf` |
| screens | `docs/projects/xpm-app/screens/web/shells/osnovnoj/index.md` | draft | `sha256:7ae6731697b2026d51c0900ad2b5899f647bdb442a5794fad933e2e2d17f05af` |
| screens | `docs/projects/xpm-app/screens/web/shells/polotno/index.md` | draft | `sha256:0fbfc6b013feca027448367cec36d568571650410811e7a2a14082cf4121c76a` |
| screens | `docs/projects/xpm-app/screens/web/texts.md` | — | `sha256:ce86021f5813d53c63599a5628b904be9e53c20741f958d491c957368710c8c3` |
| user | `docs/projects/xpm-app/user.md` | — | `sha256:05404b10917965f1125a720e8c11655e927cc69e9e8abd0ec5592f9296dcfc86` |
| vision | `docs/projects/xpm-app/vision.md` | draft | `sha256:2e9cb97fe5cbd4bd1c28d4d690c22090b95c6ce87812f145056f2bc39b60bea4` |
| voice-product | `docs/projects/xpm-app/voice.product.yaml` | draft | `sha256:19789c629e0d8da04d3108b880cc72d5bac6d0ce27591548e1407c2cd99ad481` |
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

0 error · 20 warning · 5 hint — вход без ошибок: этап можно публиковать, когда готов его вход по phases.md (ДС в холсте); предупреждения — доклад заказчику, решает он.

Блок PRE ux 12/02 §2: незаполненных пунктов 17 — доклад заказчику, пункт закрывает исполнитель слоя проекта: PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karty-proekta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `obuchenie-metodu` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `podgotovki-karty` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) и ещё 9

| тяжесть | правило | где | что |
|---|---|---|---|
| warning | R-MAT-012 | art-direction art-direction#/moodboard/1 | проверка входа: у референса 4 нет: значения |
| warning | R-MAT-012 | art-direction art-direction#/moodboard/4 | проверка входа: у референса 5 нет: значения |
| warning | R-MAT-012 | design-system system | проверка входа: ДС не утверждена (proposed) — макет рисуется из утверждённой ДС |
| warning | R-MAT-011 | block blok-pod-tochkoj#/collection/volume | PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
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
