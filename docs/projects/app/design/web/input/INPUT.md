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
- ne-najdeno
- obuchenie-i-baza
- podgotovka-k-vstreche
- spisok-pravok
- versiya-i-vygruzka
- vse-proekty
built_by: canvas_input
acceptance_widths:
- 2560
- 1920
- 1440
- 1280
demo_anchor: '2026-12-07'
check:
  error: 3
  warning: 29
  hint: 0
files:
  ACCEPTANCE.md: sha256:1535366a155eef99fef93b29743887f6f68b219bebdb5caaf34531d8ea24ae2b
  assets.md: sha256:aac935bc8922ba05cce43feed2659c6bee2f79aa8ac936612a7a2cae30833eaa
  brief.yaml: sha256:ec3193533963309802c1d06e8232a6cff467c0de0a2b34e581b5154b21127b97
  contract.md: sha256:08f543d98907f62939911431fa8b3162c86de6f8f4cfad155e49517af151d04d
  copy.md: sha256:7614291fc9928a0f0c08719d15755e5449e28c94311d15cd676c4c6566e6ff09
  demo-data.json: sha256:6d3930db0afcca9172d604d1057ada366c5d8cf56585d755169f18f4b6e409d0
  refs.md: sha256:ef809d0c87a3bb02baae57d9a75b6ba63c7182fb5949f1acd500e9944d39d03e
manifest: sha256:0df4034dc927f077805e95afe21949fde1ce037ca3a47b129b85c4e25f5f279a
---
# Вход холста — `web` (web · app), этап `mockup`

Производный файл: вход собирает `scripts/project/canvas_input.py build app web --stage mockup` из источников ниже; руками вход не правится — изменился источник, вход пересобирается. Исполнитель читает файлы этой папки и источники из таблицы по их путям: копий источников во входе нет.

Партия входа: element, fajly-karty, holst, karty-v-proekte, ne-najdeno, obuchenie-i-baza, podgotovka-k-vstreche, spisok-pravok, versiya-i-vygruzka, vse-proekty (все единицы поверхности).

Ширины приёмки: 2560, 1920, 1440, 1280 — набор проекта, строка «Ширины приёмки» раздела «Условия холста» ARTIFACTS.md.

## Источники

| документ | путь | статус | отпечаток |
|---|---|---|---|
| action | `docs/projects/app/action.md` | — | `sha256:45264c5a6f009dd5f92ae364a086058190424beeb0d723e42fbf3a22b9795f4e` |
| capability | `docs/projects/app/capability/web.md` | — | `sha256:6f932ae09b22156c2ad9f687de743a0b55595e3cc810b6784f9bf332264fcc25` |
| artifacts | `docs/projects/app/design/ARTIFACTS.md` | — | `sha256:55fcb709a09a5b794c12b30f97c236f53c4e2b617af8fa6959b733e76a1de4f8` |
| design-md | `docs/projects/app/design/DESIGN.md` | — | `sha256:b94343f997ebc4349b295070de779211594e3b1d60f787572a3a4f8a2c4d863e` |
| ds-project | `docs/projects/app/design/_design-system/project` | — | `sha256:eba84afeda8e3cc1a422e9c8acdf57b99aaaf5df6afea32c85a3485114ebf7ed` |
| app-brief | `docs/projects/app/design/app-brief.yaml` | proposed | `sha256:df48c7c4068e1c27346fa64fc7ee4e8511a4f897cceca71da9bfafd09842cc4b` |
| brand | `docs/projects/app/design/brand.yaml` | draft | `sha256:6558f15250103a6cb4f1ae6452761086efd8f7731b28f8f18601e96dfd2bba20` |
| tokens-css | `docs/projects/app/design/system.tokens.css` | — | `sha256:4f405a6e0804a6d2eebcf4c6e13ac6502518f4bf17cc25e77208545e53cbd00e` |
| tokens | `docs/projects/app/design/system.tokens.json` | — | `sha256:cb18e1fb79d66885e5ac1c54e95da061c03dffe95760bc6810883d9d15e540b2` |
| system | `docs/projects/app/design/system.yaml` | proposed | `sha256:076b65eb392da8a58e14cc841d57127024665cc6e4fe16cc228e1d6f4630b084` |
| ia | `docs/projects/app/interface/web/ia.yaml` | draft | `sha256:d9f225d26895559c16db3e8b0236144d837a112a62aa37c0dd54f1ff71ce9107` |
| story-map | `docs/projects/app/interface/web/story-map.yaml` | draft | `sha256:8d0760788c9b483cec8477b0a816c3459cb7ed0e7e2e20144dee41e5bfb62a2a` |
| object | `docs/projects/app/object.md` | — | `sha256:32c794a549c192fb2fe575ce8335564c87dd769a696189e948b10560ee075aa9` |
| screens | `docs/projects/app/screens/web/blocks/arkhiv-proekta/index.md` | draft | `sha256:01630db34912d79822ab435fa3d6f4ff31329d1c1fd590c628a8eadc5ad2bd89` |
| screens | `docs/projects/app/screens/web/blocks/blok-pod-tochkoj/index.md` | draft | `sha256:531965a89b1a11c78c6289a7fb239a8c05352872a89c8ee2eeacf3f95ebb3e09` |
| screens | `docs/projects/app/screens/web/blocks/dvizhenie-po-karte/index.md` | draft | `sha256:0caa84cc9ba5734abc61376bfa25d12258b3634094af45a7159d37c4b69350c8` |
| screens | `docs/projects/app/screens/web/blocks/fajly-v-strategii/index.md` | draft | `sha256:739b3762dcb4c7552e9382b94c3dd932304ee288a97c421853764d6bf52c4774` |
| screens | `docs/projects/app/screens/web/blocks/istoriya-pravok/index.md` | draft | `sha256:c0e24c4a7f318ef98fcb630748d9d35d4dfb96ac01cfaa337e10f758a2ee60b3` |
| screens | `docs/projects/app/screens/web/blocks/karta-processa/index.md` | draft | `sha256:76da9daad70a04596ce84915f5379a7e8109a69e0253bc2834535836f686d0f5` |
| screens | `docs/projects/app/screens/web/blocks/karty-proekta/index.md` | draft | `sha256:8ec46c5a1151f2e883b0ae2d93f755945e8881cc66e369ba72371413bfe6ec9d` |
| screens | `docs/projects/app/screens/web/blocks/kommentarii-elementa/index.md` | draft | `sha256:f144106c053b01cc3cfce5ff6285022b94bb76653b89a9f6caefa49887bbc6bf` |
| screens | `docs/projects/app/screens/web/blocks/metki/index.md` | draft | `sha256:1d3fb151a93a1e141143e6b348dd2faf298a6e33494ec8d4ea069bac6fc5aa35` |
| screens | `docs/projects/app/screens/web/blocks/nakhodki-i-probely/index.md` | draft | `sha256:d30553402680ca73bec892d23ce591a7de4cb491b57511a91f6abf65cdee566b` |
| screens | `docs/projects/app/screens/web/blocks/obuchenie-metodu/index.md` | draft | `sha256:78b83fd36263fcaf622168120f8fd2965932f3d8a71ef00061a769c3be73d4bc` |
| screens | `docs/projects/app/screens/web/blocks/otvet-na-nakhodku/index.md` | draft | `sha256:6d387d7d6960ad1269f04cb63afd987bcb22b691685a998a802064a78bac378f` |
| screens | `docs/projects/app/screens/web/blocks/podgotovka-vstrechi/index.md` | draft | `sha256:90c893c28c55f776763c55f27143881d789726e1f60ea401cea3c378db1143bd` |
| screens | `docs/projects/app/screens/web/blocks/podgotovki-karty/index.md` | draft | `sha256:9104ce3c55b06055cb4c21342f1c3af3006f4ca88541370c7045bdc9f462b368` |
| screens | `docs/projects/app/screens/web/blocks/podrobnosti-elementa/index.md` | draft | `sha256:7910f35310b202fdf2ff267b24cd08097399de601ba0b951c9522b834716a9e6` |
| screens | `docs/projects/app/screens/web/blocks/polnota-karty/index.md` | draft | `sha256:3e83d0a338b954830e54ea5fe6dd33e1b5bdc579d87e08103447aee68c45e759` |
| screens | `docs/projects/app/screens/web/blocks/pravka-karty/index.md` | draft | `sha256:490decd315d7ff924f59cbbc41d352897b645c29a251170e43f631ee5847bdd7` |
| screens | `docs/projects/app/screens/web/blocks/pravki-agenta/index.md` | draft | `sha256:5bb6a0229134e14c031c1df38cc146a81dbb48631116e91e992861165e685d14` |
| screens | `docs/projects/app/screens/web/blocks/proekty-zakazchikov/index.md` | draft | `sha256:2fe780da4e1abb6eb5a3b1cb91c574c15ae242405fffbf1ff1cd58070c04e78e` |
| screens | `docs/projects/app/screens/web/blocks/stolknovenie-pravok/index.md` | draft | `sha256:3e36b206c710ef158527f5365fbcda18c39a6761a3de097e1b250a50982077ff` |
| screens | `docs/projects/app/screens/web/blocks/svyazi-s-metodami/index.md` | draft | `sha256:620016eefbc53d5e1a0bf16fe60205490d34812619c10adb4a8c3bc22132ab5b` |
| screens | `docs/projects/app/screens/web/blocks/versiya-karty/index.md` | draft | `sha256:645c6c9ca0143020080df53750d8f5bf7da399ee65c68031eed0d510c87dbf96` |
| screens | `docs/projects/app/screens/web/blocks/vygruzki-karty/index.md` | draft | `sha256:8c31f83bded81f75e158c0932c0080f0bba02e2b808c447b62ab4d14026b0bf6` |
| screens | `docs/projects/app/screens/web/blocks/vygruzki-podgotovki/index.md` | draft | `sha256:1198e6f7e6f08bbe308693ce0429a6fec3350734eb694516392245fce7fe4178` |
| screens | `docs/projects/app/screens/web/map.md` | draft | `sha256:19a015a1fa3c5a42cb646f432d8aa2a79782c9eaf620f61d3410d24350951ac6` |
| screens | `docs/projects/app/screens/web/screens` | — | `sha256:aac5a7153f7e1cb620aa946977e6f2613667edad8c862b08756d7f66e3c70680` |
| screens | `docs/projects/app/screens/web/screens/element/index.md` | draft | `sha256:e002291be7942fda6046f6c5cceaf3c18ff0fd4bf061a98fd07f18f4e270f1c3` |
| screens | `docs/projects/app/screens/web/screens/fajly-karty/index.md` | draft | `sha256:f34cf82476ed7a8b9cc5a6a1102237517ea807d01f29bc4696f7700ccbd40393` |
| screens | `docs/projects/app/screens/web/screens/holst/index.md` | draft | `sha256:1ec4071f4f7b09a4f7c8bb84882c5ae4efb24d687f971c7a51a8da902386e4f7` |
| screens | `docs/projects/app/screens/web/screens/karty-v-proekte/index.md` | draft | `sha256:c98bfb4a676f05d7d018b8e4ce0612047af2f6bfbf790d2b4b7746218c8353c5` |
| screens | `docs/projects/app/screens/web/screens/ne-najdeno/index.md` | draft | `sha256:11f8af7746d41147822796302d2d00f7a54d7e507914e658762c2aca6de9232e` |
| screens | `docs/projects/app/screens/web/screens/obuchenie-i-baza/index.md` | draft | `sha256:2169a9360b47d89eccaed3357ba4c18c1a09349e69669e62ebba93313b3a530b` |
| screens | `docs/projects/app/screens/web/screens/podgotovka-k-vstreche/index.md` | draft | `sha256:2c8604662d0edc4ba609e212e3735dc0380764f55a3dbbab3749df748b06d4a8` |
| screens | `docs/projects/app/screens/web/screens/spisok-pravok/index.md` | draft | `sha256:5ce2df3c2c0d3f4266e994e5d7f283ae9d8659a3d4f30b2b91366cbb2f6af3d8` |
| screens | `docs/projects/app/screens/web/screens/versiya-i-vygruzka/index.md` | draft | `sha256:273a033d58ee71837fc119dea9698cd438ac4c57d38f0053c55ba9bd3a84f884` |
| screens | `docs/projects/app/screens/web/screens/vse-proekty/index.md` | draft | `sha256:804c6a86c45d5c3ddd9f1e709277f778c87592dade20a00a0929c5cefd177cc2` |
| screens | `docs/projects/app/screens/web/shells/osnovnoj/index.md` | draft | `sha256:702b2f683177a6fb2fe48606ffe7179e1379f317e2228ec5f66d24b14717dea9` |
| screens | `docs/projects/app/screens/web/shells/polotno/index.md` | draft | `sha256:27da9ebbc810fc20cbf68ea2e8cca715668f1440843ffe41cf4f9a726ecf52a3` |
| screens | `docs/projects/app/screens/web/texts.md` | — | `sha256:99e010401cf481e182c24ad79710548d186e2ab6fe1a51ad63cde70b6397c891` |
| user | `docs/projects/app/user.md` | — | `sha256:3cf815324831bf5a6425c0ae2ed9ed8f76bef950a7ebb5a4a7fc0f6d82557de1` |
| vision | `docs/projects/app/vision.md` | stable | `sha256:56a5502022d62177d78301370f96246ea36a13956cb11c2870cccbf613ffc53c` |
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

- ассетов поверхности нет (манифеста design/<surface>/assets/manifest.yaml нет): иллюстраций мест во входе нет — пустое состояние без иллюстрации или заглушка
- ДС не утверждена или карты решений нет: облик макета — из неутверждённой ДС, решение — за заказчиком

## Итог проверки

3 error · 29 warning · 0 hint — этап не публикуется, пока ошибки не закрыты; предупреждения — доклад заказчику, решает он.

Блок PRE ux 12/02 §2: незаполненных пунктов 26 — доклад заказчику, пункт закрывает исполнитель слоя проекта: PRE-14: у коллекции блока `blok-pod-tochkoj` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `fajly-v-strategii` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `istoriya-pravok` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karta-processa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `karty-proekta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `kommentarii-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `nakhodki-i-probely` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12); PRE-14: у коллекции блока `obuchenie-metodu` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) и ещё 18

| тяжесть | правило | где | что |
|---|---|---|---|
| error | R-MAT-012 | input contract.md | проверка входа: остаток шаблона «{{name}}» в contract.md — поле источника не заполнено |
| error | R-MAT-012 | input copy.md | проверка входа: остаток шаблона «{{name}}» в copy.md — поле источника не заполнено |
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
| warning | R-MAT-011 | block podgotovka-vstrechi#/collection/volume | PRE-14: у коллекции блока `podgotovka-vstrechi` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block podgotovki-karty#/collection/volume | PRE-14: у коллекции блока `podgotovki-karty` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block podrobnosti-elementa#/collection/volume | PRE-14: у коллекции блока `podrobnosti-elementa` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block polnota-karty#/collection/volume | PRE-14: у коллекции блока `polnota-karty` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block pravki-agenta#/collection/volume | PRE-14: у коллекции блока `pravki-agenta` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block proekty-zakazchikov#/collection/volume | PRE-14: у коллекции блока `proekty-zakazchikov` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block svyazi-s-metodami#/collection/volume | PRE-14: у коллекции блока `svyazi-s-metodami` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | block versiya-karty#/collection/volume | PRE-14: у коллекции блока `versiya-karty` нет collection.volume {typical, max} — демо-набор берёт 20 и 5000 записей (ux 13/04 §12) |
| warning | R-MAT-011 | screen element | второй вход: экран `element` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen fajly-karty | второй вход: экран `fajly-karty` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen holst | второй вход: экран `holst` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen karty-v-proekte | второй вход: экран `karty-v-proekte` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen ne-najdeno | второй вход: экран `ne-najdeno` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen obuchenie-i-baza | второй вход: экран `obuchenie-i-baza` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen podgotovka-k-vstreche | второй вход: экран `podgotovka-k-vstreche` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen spisok-pravok | второй вход: экран `spisok-pravok` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen versiya-i-vygruzka | второй вход: экран `versiya-i-vygruzka` — draft: вход холста кабинета собирается на stable-экранах |
| warning | R-MAT-011 | screen vse-proekty | второй вход: экран `vse-proekty` — draft: вход холста кабинета собирается на stable-экранах |
