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
demo_anchor: '2026-12-02'
check:
  error: 0
  warning: 21
  hint: 5
files:
  ACCEPTANCE.md: sha256:cabcdb0f286a7fb5fe4fc703f56faec7e86d35b8a725fe36baaf851f923973ad
  assets.md: sha256:aac935bc8922ba05cce43feed2659c6bee2f79aa8ac936612a7a2cae30833eaa
  brief.yaml: sha256:64162533e1b966efea9e91d0d3240ad8b6c6d1d138b95685e2eade718ae5e742
  contract.md: sha256:df23bb996d88c17f71ba78f2296f5de38a1008550b31aa6c68c0523bda6bb564
  copy.md: sha256:afa531bd3adb70e06d2dadbe40c0e202573f13b806200239a29c1234e6898603
  demo-data.json: sha256:80171cac8b06e31b256d72b355a4a64ec2fd94b31f71b6ea9082877cf162a19b
  refs.md: sha256:ef809d0c87a3bb02baae57d9a75b6ba63c7182fb5949f1acd500e9944d39d03e
manifest: sha256:ab7d94584e66acafd7a8619b8c12ba02e88af0af6cef4613231584ff23f0825d
---
# Вход холста — `web` (web · app), этап `mockup`

Производный файл: вход собирает `scripts/project/canvas_input.py build app web --stage mockup --screen element,fajly-karty,holst,karty-v-proekte,obuchenie-i-baza,spisok-pravok` из источников ниже; руками вход не правится — изменился источник, вход пересобирается. Исполнитель читает файлы этой папки и источники из таблицы по их путям: копий источников во входе нет.

Партия входа: element, fajly-karty, holst, karty-v-proekte, obuchenie-i-baza, spisok-pravok — остальные единицы в «Пробелах».

Ширины приёмки: 2560, 1920, 1440, 1280 — набор проекта, строка «Ширины приёмки» раздела «Условия холста» ARTIFACTS.md.

## Источники

| документ | путь | статус | отпечаток |
|---|---|---|---|
| action | `docs/projects/app/action.md` | — | `sha256:4b0058587d79db0afb91a7dcdf39c8c0c77f44b74a9d9e231647d526d7586cf6` |
| capability | `docs/projects/app/capability/web.md` | — | `sha256:bb490345d30ac1f529e3eb8ef09d67bcb4f99b267e7f646a52ef4a4d381a870a` |
| artifacts | `docs/projects/app/design/ARTIFACTS.md` | — | `sha256:92f189b90b17aa5936050b7e7a9ac0085518671e76844d96853c917f425aa65d` |
| design-md | `docs/projects/app/design/DESIGN.md` | — | `sha256:1f3a99dc88627cf3b36d8486807a8636f4d4004dc2a4041266962b7467ce902b` |
| ds-project | `docs/projects/app/design/_design-system/project` | — | `sha256:b64cfdb06e525b0b1c9618eada1224e6b07618ab124da03ea508cf76d99205e2` |
| app-brief | `docs/projects/app/design/app-brief.yaml` | proposed | `sha256:8890cfc74f927332eba655d442f7b2ab03811833d5ebc20264c31ecf963ca2ef` |
| brand | `docs/projects/app/design/brand.yaml` | draft | `sha256:6558f15250103a6cb4f1ae6452761086efd8f7731b28f8f18601e96dfd2bba20` |
| tokens-css | `docs/projects/app/design/system.tokens.css` | — | `sha256:6fd1878c93268e1b2ab19cbbc9616b3a6e13b35d36e91f5d7dd2cc9f771df4fc` |
| tokens | `docs/projects/app/design/system.tokens.json` | — | `sha256:f720e034f4ceb3a7e4a67baac6981ce13fa296bfe844a77affb7025b56461183` |
| system | `docs/projects/app/design/system.yaml` | proposed | `sha256:e1c62ecd21da9b09517a36768eee96a70b8411bfdde079963c37b2cc51f3c4c0` |
| ia | `docs/projects/app/interface/web/ia.yaml` | draft | `sha256:d9f225d26895559c16db3e8b0236144d837a112a62aa37c0dd54f1ff71ce9107` |
| story-map | `docs/projects/app/interface/web/story-map.yaml` | draft | `sha256:921db4aa096d8e1c89c46bf0f6900c27d5b5fd4fdac3b26b91e6940d6ba0b445` |
| object | `docs/projects/app/object.md` | — | `sha256:2be9b82581898617c69ebd933472daa870440171f5192e8cb80201c431a1ed73` |
| screens | `docs/projects/app/screens/web/blocks/blok-pod-tochkoj/index.md` | draft | `sha256:b23df6791e0c521d356f0fc9f77847fc20199e7b832ac1b1c056b26caa32b7c9` |
| screens | `docs/projects/app/screens/web/blocks/dvizhenie-po-karte/index.md` | draft | `sha256:7e8519863d2f3633736316418d6e4dc258565d784975258a742aaa14ae1208ad` |
| screens | `docs/projects/app/screens/web/blocks/fajly-v-strategii/index.md` | draft | `sha256:739b3762dcb4c7552e9382b94c3dd932304ee288a97c421853764d6bf52c4774` |
| screens | `docs/projects/app/screens/web/blocks/istoriya-pravok/index.md` | draft | `sha256:c0e24c4a7f318ef98fcb630748d9d35d4dfb96ac01cfaa337e10f758a2ee60b3` |
| screens | `docs/projects/app/screens/web/blocks/karta-processa/index.md` | draft | `sha256:8d0b77ad0feabb7255186cff964622496334a10fec85072f423bef1e503312a2` |
| screens | `docs/projects/app/screens/web/blocks/karty-proekta/index.md` | draft | `sha256:c2b1b612196b90fa747c71bd69bedc4f19dd824a0d7a851ba3bd44c1a81e49d1` |
| screens | `docs/projects/app/screens/web/blocks/kommentarii-elementa/index.md` | draft | `sha256:e40b010cf8094d44c262de456e73edc8c0c5ea120804fc735ba3ae939873e264` |
| screens | `docs/projects/app/screens/web/blocks/metki/index.md` | draft | `sha256:1d3fb151a93a1e141143e6b348dd2faf298a6e33494ec8d4ea069bac6fc5aa35` |
| screens | `docs/projects/app/screens/web/blocks/nakhodki-i-probely/index.md` | draft | `sha256:231b77e127cce09f0893822cbb0fc085c1dd71f8a4768aec13e49aee30ea0d2f` |
| screens | `docs/projects/app/screens/web/blocks/obuchenie-metodu/index.md` | draft | `sha256:2bf4a347146ca86b61f03985076bfb64d27d6a13e9e094e632ea9a735a3a26c2` |
| screens | `docs/projects/app/screens/web/blocks/otvet-na-nakhodku/index.md` | draft | `sha256:add1eacd6d0992890475d298c66c897209369c3707e17372c32916e044d8da55` |
| screens | `docs/projects/app/screens/web/blocks/podgotovka-vstrechi/index.md` | draft | `sha256:90c893c28c55f776763c55f27143881d789726e1f60ea401cea3c378db1143bd` |
| screens | `docs/projects/app/screens/web/blocks/podgotovki-karty/index.md` | draft | `sha256:9104ce3c55b06055cb4c21342f1c3af3006f4ca88541370c7045bdc9f462b368` |
| screens | `docs/projects/app/screens/web/blocks/podrobnosti-elementa/index.md` | draft | `sha256:09eb8c52f049af9c96fb56b9f0e828a22aadf82f2868e83e9b1838a412e977f0` |
| screens | `docs/projects/app/screens/web/blocks/polnota-karty/index.md` | draft | `sha256:3e83d0a338b954830e54ea5fe6dd33e1b5bdc579d87e08103447aee68c45e759` |
| screens | `docs/projects/app/screens/web/blocks/pravka-karty/index.md` | draft | `sha256:3865bfd2d1d1a81660c6c226c0b69335b596dd5623b3dd1b981385e1ca76cce8` |
| screens | `docs/projects/app/screens/web/blocks/pravki-agenta/index.md` | draft | `sha256:5bb6a0229134e14c031c1df38cc146a81dbb48631116e91e992861165e685d14` |
| screens | `docs/projects/app/screens/web/blocks/proekty-zakazchikov/index.md` | draft | `sha256:76d5c93dd655b88f63597875b39c3f52fa340fbfffde18a1eaf5e7a671692a21` |
| screens | `docs/projects/app/screens/web/blocks/stolknovenie-pravok/index.md` | draft | `sha256:3e36b206c710ef158527f5365fbcda18c39a6761a3de097e1b250a50982077ff` |
| screens | `docs/projects/app/screens/web/blocks/svyazi-s-metodami/index.md` | draft | `sha256:620016eefbc53d5e1a0bf16fe60205490d34812619c10adb4a8c3bc22132ab5b` |
| screens | `docs/projects/app/screens/web/blocks/versiya-karty/index.md` | draft | `sha256:a19e6615c17ad762b382793b39d669707ef4c51e8d56abf500f46f4d96d5817e` |
| screens | `docs/projects/app/screens/web/blocks/vygruzki-karty/index.md` | draft | `sha256:575c1888787106975a96100cbcb19515ad820daccd0d899d8594a0f8395f13d1` |
| screens | `docs/projects/app/screens/web/map.md` | draft | `sha256:7d7c4eb3cba27948db93b36aa6d02a4b61ffaf905a4d12793d3784338b22ba53` |
| screens | `docs/projects/app/screens/web/screens` | — | `sha256:740472e2e6989cf3718417bad4d6124634f3d3a6b62439926433a2172a901e7b` |
| screens | `docs/projects/app/screens/web/screens/element/index.md` | draft | `sha256:355e7ec30821cbebaaa3e5b61e34d7e05f36df8fb39450404233cbae50712b44` |
| screens | `docs/projects/app/screens/web/screens/fajly-karty/index.md` | draft | `sha256:bcdcaa44298b270d89186b6398a9893f2dbcef557a132aefdfe8de5419f52e52` |
| screens | `docs/projects/app/screens/web/screens/holst/index.md` | draft | `sha256:186fae877f56ccfbc2b2f61c875ba7ff93454ce4d06bd94c8dbdcfd8a603c727` |
| screens | `docs/projects/app/screens/web/screens/karty-v-proekte/index.md` | draft | `sha256:cb4a37dd976213a206b2972fb6ab56742c953f26b99fd8a19f5e01a4ca8ce42b` |
| screens | `docs/projects/app/screens/web/screens/obuchenie-i-baza/index.md` | draft | `sha256:b389b26dd576d4b1431fd62d3dffcad5407a3ef521b4a0ea4c12c9b0aff0634f` |
| screens | `docs/projects/app/screens/web/screens/spisok-pravok/index.md` | draft | `sha256:3ed83da7864470a229a18ee7a26a9ad92d29c4f6fc1719c6ed41ab9083ced1fe` |
| screens | `docs/projects/app/screens/web/shells/osnovnoj/index.md` | draft | `sha256:9c2c220bab5e264b0ae28c50ef2d368963d3a31de2bfbedc72aff4f4f95aba6a` |
| screens | `docs/projects/app/screens/web/shells/polotno/index.md` | draft | `sha256:93304c58f492c59adf99ed7f421acee396d79fd628138920373b1ea85e7863ac` |
| screens | `docs/projects/app/screens/web/texts.md` | — | `sha256:4d8e7228941efbb2cf5e5ce47e8e137cf7301ca2e7c40d8fd2c44615a4bc4f90` |
| user | `docs/projects/app/user.md` | — | `sha256:76df65da5f67246a5d13f436868b74dfcb4f2bbd4e8dc0e53726fce0d0141aa7` |
| vision | `docs/projects/app/vision.md` | draft | `sha256:434bc405506013f2774f7acf9280407c6f6371ddd076c9bb7aae0f442f03a79b` |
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

0 error · 21 warning · 5 hint — вход без ошибок: этап можно публиковать, когда готов его вход по phases.md (ДС в холсте); предупреждения — доклад заказчику, решает он.

Блок PRE ux 12/02 §2: незаполненных пунктов 18 — доклад заказчику, пункт закрывает исполнитель слоя проекта: PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `fajly-v-strategii` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karty-proekta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `obuchenie-metodu` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) и ещё 10

| тяжесть | правило | где | что |
|---|---|---|---|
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
