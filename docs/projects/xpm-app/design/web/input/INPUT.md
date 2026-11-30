---
stage: mockup
project: xpm-app
surface: web
route: app
units:
- element
- holst
built_by: canvas_input
acceptance_widths:
- 2560
- 1920
- 1440
- 1280
demo_anchor: '2026-11-30'
check:
  error: 0
  warning: 12
  hint: 5
files:
  ACCEPTANCE.md: sha256:867e9decd760791cf87f4fcaa1bc628a0041ea727522677ad0b6ef9a5a20b7cb
  assets.md: sha256:aac935bc8922ba05cce43feed2659c6bee2f79aa8ac936612a7a2cae30833eaa
  brief.yaml: sha256:9db00fc4eee23ad72d5ed2b0935898e76c2d6727411fd1d86d08479af17e6cd2
  contract.md: sha256:6392a78961f6527242dccb6a9690cc4c8acd778498493f0a1f2e3d0e4f190766
  copy.md: sha256:337f8e0526ec20ae589c3f1b9aee0d9e0fe42ca8eae03070b980bf0eba19455a
  demo-data.json: sha256:9c1ec5d895367cc5b8f98d5f78f961e4afda281be0a26e8f4856f0efa7da9c62
  refs.md: sha256:ef809d0c87a3bb02baae57d9a75b6ba63c7182fb5949f1acd500e9944d39d03e
manifest: sha256:efe06b9995585b159e61d67a5cb3f3ad653432e8c6a7e2fdaf0555824457789b
---
# Вход холста — `web` (web · app), этап `mockup`

Производный файл: вход собирает `scripts/project/canvas_input.py build xpm-app web --stage mockup --screen element,holst` из источников ниже; руками вход не правится — изменился источник, вход пересобирается. Исполнитель читает файлы этой папки и источники из таблицы по их путям: копий источников во входе нет.

Партия входа: element, holst — остальные единицы в «Пробелах».

Ширины приёмки: 2560, 1920, 1440, 1280 — набор проекта, строка «Ширины приёмки» раздела «Условия холста» ARTIFACTS.md.

## Источники

| документ | путь | статус | отпечаток |
|---|---|---|---|
| action | `docs/projects/xpm-app/action.md` | — | `sha256:88d698181f4dd29ddd53a60f9f1abf6e8c0b06600bb3677d4d0275de6693b6f4` |
| capability | `docs/projects/xpm-app/capability/web.md` | — | `sha256:ff7d1dce4bc33ec1d06485d59b964bb7783802e0f8472919e2047a056c61754e` |
| artifacts | `docs/projects/xpm-app/design/ARTIFACTS.md` | — | `sha256:34b51f89a3aa0549121d6663940e4c30367cfa787981217943a05c44e3ab15fb` |
| design-md | `docs/projects/xpm-app/design/DESIGN.md` | — | `sha256:7e10368646a1528ab188897f546d3050eca718c784f824cbe996b62e0258b638` |
| ds-project | `docs/projects/xpm-app/design/_design-system/project` | — | `sha256:7f5256d3b83326476ab5b9887f8ce714d8ed4fe0a68e4e05fb251012166013d4` |
| app-brief | `docs/projects/xpm-app/design/app-brief.yaml` | proposed | `sha256:3967d790b63c4eade942706b7c49483f6f3cdee2ef4038ce70ba46673250acb6` |
| brand | `docs/projects/xpm-app/design/brand.yaml` | draft | `sha256:3e91210fb2ff697d2d441ea3b5cde93bd686c6700d50b940c2b94af54a213e4b` |
| tokens-css | `docs/projects/xpm-app/design/system.tokens.css` | — | `sha256:46f69be779d1d6de75af904755696dfdd50701a9d215f18cf38de11337a83cec` |
| tokens | `docs/projects/xpm-app/design/system.tokens.json` | — | `sha256:aef2ead09bbd1ab1d2dd5805ae9ab0ed272dafca901217f765720d04fa840e15` |
| system | `docs/projects/xpm-app/design/system.yaml` | proposed | `sha256:4fd97e4f4526cb3ffff0b0cc9cb2ad6252184278edc2a2017eb6ecc77a2af06f` |
| ia | `docs/projects/xpm-app/interface/web/ia.yaml` | draft | `sha256:fcf674c216809f78423c86c3fddf9328a61b7fc27a82a3ee5a1608c412ecd76c` |
| story-map | `docs/projects/xpm-app/interface/web/story-map.yaml` | draft | `sha256:4e3acd36d86d803ba3450936268217fb0002ecdfe47669b03c71ec1e1acf6ebe` |
| object | `docs/projects/xpm-app/object.md` | — | `sha256:8f3d03be77f84a80bb5a28d9898d0cc6a311425e29d1a896b53ed1e04b79bd3f` |
| screens | `docs/projects/xpm-app/screens/web/blocks/blok-pod-tochkoj/index.md` | draft | `sha256:0b45ede656b63bbdfac0f47257275212b5c7687cebee2f3e4cd8685d8db7ebaf` |
| screens | `docs/projects/xpm-app/screens/web/blocks/dvizhenie-po-karte/index.md` | draft | `sha256:684c502683ee82a727dcb7d528187ec1376b1505fb895d54aef652cee6aad8ec` |
| screens | `docs/projects/xpm-app/screens/web/blocks/istoriya-pravok/index.md` | draft | `sha256:c0e24c4a7f318ef98fcb630748d9d35d4dfb96ac01cfaa337e10f758a2ee60b3` |
| screens | `docs/projects/xpm-app/screens/web/blocks/karta-processa/index.md` | draft | `sha256:e62c4dba1bbf02100dacb8729f3d1b62e55a44756014a46462ab221ce3f858f3` |
| screens | `docs/projects/xpm-app/screens/web/blocks/karty-proekta/index.md` | draft | `sha256:70acf85e412b0d72af3294494502dc1adeffcd45402ce91613b8ee8c93439ef6` |
| screens | `docs/projects/xpm-app/screens/web/blocks/kommentarii-elementa/index.md` | draft | `sha256:e40b010cf8094d44c262de456e73edc8c0c5ea120804fc735ba3ae939873e264` |
| screens | `docs/projects/xpm-app/screens/web/blocks/metki/index.md` | draft | `sha256:1d3fb151a93a1e141143e6b348dd2faf298a6e33494ec8d4ea069bac6fc5aa35` |
| screens | `docs/projects/xpm-app/screens/web/blocks/nakhodki-i-probely/index.md` | draft | `sha256:6ef791d3fb2c899fecadb71bacc6936280280055941e4a6b83dfda0663dfff33` |
| screens | `docs/projects/xpm-app/screens/web/blocks/obuchenie-metodu/index.md` | draft | `sha256:b4816bddc44552bb8f453d66179cc77ab99ff14787e0ed7227d693a1b34c3534` |
| screens | `docs/projects/xpm-app/screens/web/blocks/otvet-na-nakhodku/index.md` | draft | `sha256:add1eacd6d0992890475d298c66c897209369c3707e17372c32916e044d8da55` |
| screens | `docs/projects/xpm-app/screens/web/blocks/podgotovka-vstrechi/index.md` | draft | `sha256:90c893c28c55f776763c55f27143881d789726e1f60ea401cea3c378db1143bd` |
| screens | `docs/projects/xpm-app/screens/web/blocks/podrobnosti-elementa/index.md` | draft | `sha256:912a9f915f7ac24f7d8854a8e2a59dc73638e18082353c921d2e9dbb539edb4e` |
| screens | `docs/projects/xpm-app/screens/web/blocks/polnota-karty/index.md` | draft | `sha256:3e83d0a338b954830e54ea5fe6dd33e1b5bdc579d87e08103447aee68c45e759` |
| screens | `docs/projects/xpm-app/screens/web/blocks/pravka-karty/index.md` | draft | `sha256:3b5c9561c2207827fd77290c2fa48957e68d2bc41add9689a934b8f346817bd9` |
| screens | `docs/projects/xpm-app/screens/web/blocks/pravki-agenta/index.md` | draft | `sha256:6f5f33ddd8aeec30e723cae5b1c2d7ef4dea6df720b22567ae6ac0e6081fa5f7` |
| screens | `docs/projects/xpm-app/screens/web/blocks/proekty-zakazchikov/index.md` | draft | `sha256:76d5c93dd655b88f63597875b39c3f52fa340fbfffde18a1eaf5e7a671692a21` |
| screens | `docs/projects/xpm-app/screens/web/blocks/stolknovenie-pravok/index.md` | draft | `sha256:322ed72046b38f5e858f9d81d8f7aa1bec7c8fc4d6526c325f59742bbc03eed6` |
| screens | `docs/projects/xpm-app/screens/web/blocks/svyazi-s-metodami/index.md` | draft | `sha256:620016eefbc53d5e1a0bf16fe60205490d34812619c10adb4a8c3bc22132ab5b` |
| screens | `docs/projects/xpm-app/screens/web/blocks/versiya-karty/index.md` | draft | `sha256:a19e6615c17ad762b382793b39d669707ef4c51e8d56abf500f46f4d96d5817e` |
| screens | `docs/projects/xpm-app/screens/web/map.md` | draft | `sha256:14568afcdc27173278ba4a73dff04485442a88ebcd53f0ce2ccc373cc3cd7003` |
| screens | `docs/projects/xpm-app/screens/web/screens` | — | `sha256:afd2a03bd14b4b15f5b2d47f43dc96ba62ed6860b39f849826cf8de06b3a3a29` |
| screens | `docs/projects/xpm-app/screens/web/screens/element/index.md` | draft | `sha256:f58e20fdd80e096c6f0cc1cf69631ca595d1c8549f41cb2e11e42f7c1b0a2679` |
| screens | `docs/projects/xpm-app/screens/web/screens/holst/index.md` | draft | `sha256:b1cd1cdfbf4c673d9dfaa4461caf33fc702be1b36ba996269cd767ac8c0b8c57` |
| screens | `docs/projects/xpm-app/screens/web/shells/osnovnoj/index.md` | draft | `sha256:1fa1e8bc25b82e7bbbd434dc3caa11d01aa676ed7b96169216ddabf0cfb89a51` |
| screens | `docs/projects/xpm-app/screens/web/shells/polotno/index.md` | draft | `sha256:dfd90e2fec6b7e50315401592c45a8f28edace1c8e778a3497765645d88519d3` |
| screens | `docs/projects/xpm-app/screens/web/texts.md` | — | `sha256:ef014f5da405196299d282882978b29346a1577d4a506a89318b065817d82c3e` |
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

- вне партии: karty-v-proekte (draft), ne-najdeno (draft), obuchenie-i-baza (draft), podgotovka-k-vstreche (draft), spisok-pravok (draft), versiya-i-vygruzka (draft), vse-proekty (draft) — во входе этих экранов нет; их вход — build --screen <id>
- ассетов поверхности нет (манифеста design/<surface>/assets/manifest.yaml нет): иллюстраций мест во входе нет — пустое состояние без иллюстрации или заглушка
- ДС не утверждена или карты решений нет: облик макета — из неутверждённой ДС, решение — за заказчиком

## Итог проверки

0 error · 12 warning · 5 hint — вход без ошибок: этап можно публиковать, когда готов его вход по phases.md (ДС в холсте); предупреждения — доклад заказчику, решает он.

Блок PRE ux 12/02 §2: незаполненных пунктов 9 — доклад заказчику, пункт закрывает исполнитель слоя проекта: PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `podrobnosti-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `svyazi-s-metodami` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); второй вход: экран `element` — draft: вход холста кабинета собирается на stable-экранах и ещё 1

| тяжесть | правило | где | что |
|---|---|---|---|
| warning | R-MAT-012 | art-direction art-direction#/moodboard/1 | проверка входа: у референса 4 нет: значения |
| warning | R-MAT-012 | art-direction art-direction#/moodboard/4 | проверка входа: у референса 5 нет: значения |
| warning | R-MAT-012 | design-system system | проверка входа: ДС не утверждена (proposed) — макет рисуется из утверждённой ДС |
| warning | R-MAT-011 | block blok-pod-tochkoj#/collection/volume | PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block istoriya-pravok#/collection/volume | PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block karta-processa#/collection/volume | PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block kommentarii-elementa#/collection/volume | PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block nakhodki-i-probely#/collection/volume | PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block podrobnosti-elementa#/collection/volume | PRE-14: у коллекции блока `podrobnosti-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block svyazi-s-metodami#/collection/volume | PRE-14: у коллекции блока `svyazi-s-metodami` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | screen element | второй вход: экран `element` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen holst | второй вход: экран `holst` — draft: вход холста кабинета собирается на stable-экранах |
| hint | R-DEBT-002 | object object#change/examples | у объекта `change` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#comment/examples | у объекта `comment` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#hint/examples | у объекта `hint` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#mark/examples | у объекта `mark` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
| hint | R-DEBT-002 | object object#material/examples | у объекта `material` пусто examples: узнающий атрибут в наборе — подписи «<имя> <n>», а не экземпляры из материалов клиента |
