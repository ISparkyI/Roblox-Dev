# GDD - New World Playbook (як робимо новий світ)

> Загальний план, за яким робиться кожен наступний світ (світ 3, 4…). Складено за досвідом світу 2.
> Коли просять «розроби план для світу N» — беремо цей файл, підставляємо числа світу N, перевіряємо гру і пишемо `GDD/World N Plan.md`.
> Пов'язане: [[Merge Your Weapon]], [[GDD - Localization]], [[World 2 Crates]], [[GDD - Admin Panel]].

---

## 0. Постійні правила

- Без Creator Store, чужих `require`/`loadstring`, плагінів, змін налаштувань безпеки.
- Не публікувати без дозволу. Без Robux-продуктів і витрат Robux. Завантаження ассетів — тільки в групу **996441586**.
- Computer use — тільки після прямого «так».
- Скрипти правимо тільки в **Edit**-режимі; після змін — нагадати про **Ctrl+S**.
- Чужі файли не видаляти й не переписувати без прохання. Перед заміною — бекап у `ServerStorage/<Щось>Backup`.
- Кольори мобів ніколи не міняти. Моби — R15, у кожного свої анімації.
- Економіка світу N дзеркалить світ 1 з множниками (див. етап 2). Економіку попередніх світів не чіпати.
- Звітів про таймінги/баланс не робити. Прев'ю-рендерів і відео користувачу не надсилати (внутрішні кадри для перевірки — можна).
- `screen_capture` зі Studio повертає чорний кадр → візуально перевіряти не можна. Після зміни моделей просити користувача глянути.

## 1. Числа світу N

| Що | Формула | Світ 2 | Світ 3 |
|---|---|---|---|
| Тіри зброї | `35*(N-1)+1 … 35*N` | 36–70 | 71–105 |
| Зони | `10*(N-1)+1 … 10*N` | 11–20 | 21–30 |
| Ділянки | по 6 на світ | Plot7–12 | Plot13–18 |
| Зсув по X | `WorldConfig.OX[N]` | 3000 | вибрати вільний (напр. 6000) |
| Аналог тіру зі світу 1 | `tier + 35*(N-1)` | T2→T37 | T2→T72 |

## 2. Етапи (по порядку)

### Етап 1 — Каркас світу
1. `WorldConfig`: додати світ N (`OX[N]`, назва, умова доступу — пройдена остання зона світу N-1). `W.of(player)` = атрибут `World`.
2. Копія спавну: `workspace.World<N>.Spawn` (лобі, Shop з `EntryZone/Fill`, ShopZone, знаки).
3. Ділянки: 6 нових `Spawn.Plots.Plot<k>` з атрибутом `World = N`, стенди `Stand1..3` (див. етап 9).
4. Портал світу N-1 → N: `AdminService.portalStart(w)` (світ 2: `CFrame.new(3000, 4, 2020)`), `WorldPortalClient` (вікно `K.makeWindow`, icon = `"Portal"`, заголовок `WORLD N`), рядки локалізації TRAVEL TO WORLD N / WELCOME TO WORLD N / CLEAR ZONE N FIRST / WORLD N COMING SOON.
5. **Перехід між світами** (`WorldService.transfer`): скидає гроші, зброю на ділянці, `Upg_*`, `Reached_*`, `Cleared_/Open_/Respawn_*`, `Crates_*` + тули сундуків, дроп на землі, ребірти; лишає Index, Gems, паси, коди, туторіал. Портал світу N → N+1 спершу ставити як `Stub = true` («WORLD N+1 COMING SOON»). Тест: дати сундук → пройти портал → у хотбарі нічого зі старого світу (помилка №12).

### Етап 2 — Економіка
- Дзеркало світу 1: світ 2 — `K_CASH = 1e12`, `K_HP = 3000`. Для світу N підібрати множники так само (ціни × K_CASH, HP мобів × K_HP), світ 1 не міняти.
- `RebirthConfig.maxTier(rebirths, world)` і `RebirthController` (`off = World*35-35`) — перевірити зсув тірів.
- `CrateConfig`: `ZONES * MAX_WORLD`, `C.ALL = 1..ZONES*MAX_WORLD` → підняти `MAX_WORLD`.

### Етап 3 — Зброя (35 тірів)
1. Blender-скрипт на кожну зброю (`/home/claude/blender/w<N>/tXX_<name>.py`), спільна бібліотека `lib.py` (Obj box/cyl, mat, export, `fix_coplanar`, `mirror_x`). Фронт = Blender −Y → Roblox −Z.
2. Експорт `.glb` → commit у сховище (`3D Models/...`) → upload `model/gltf-binary` у групу → poll `operations/<id>`.
3. Шаблон у `ReplicatedStorage.Weapons/MYW_<Name>`: атрибути `Tier, Kind (Long/Upright), MuzzleDir, DisplayScale, World, AssetId`; pivot = центр bbox; читабельна сторона −Z.
4. `WeaponConfig`: рядки `name`, `model` для кожного тіру.
5. Іконки: атласи 1024×1024, 4×4 по 256 px (`WeaponIcons.SHEETS`, `RECTS` — тісні прямокутники +4 px). Рендер як в Index, прозорий фон.
6. **Перевірка кожної зброї рендером** до заливки: дуло не запаяне (є отвір), нічого не «літає» (рукояті, мушки, планки торкаються корпусу), немає співплощинних граней.

### Етап 4 — Зони (10 штук)
1. `workspace.Zones.Zone<k>`: `Ground`, `Decor`, `Markers` (`Bounds`, точки спавну мобів; маркер 10 = центр арени боса).
2. Декор — свої моделі (Blender → glb). Мульти-матеріальний меш імпортується як MeshParts `Name, Name2, …` за порядком матеріалів → колір по рядках json.
3. Анімація оточення (медузи, бульбашки, бджоли…) — клієнтський LocalScript, працює тільки коли камера поруч (`NEAR ~220`), переживає StreamingEnabled (див. помилку №8).

### Етап 5 — Моби
1. Для кожної зони: базовий моб, міні-боси (маркери 7–9), бос (маркер 10). `ZoneService`: `Zone<k> = { default = "...", [7] = ..., [8] = ..., [9] = ..., [10] = "Boss" }`.
2. R15, унікальні анімації (Idle/Walk/Attack/Death/Roar/Float…), кольори не міняти.
3. `MobConfig`: hp, швидкість, атаки (`throw`, `serverRange`), фази.
4. Фінальний бос світу — **3 життя** (як Patient Zero): `MobRegistry R.damage` → при HP 0 і `life < lives`: `life += 1`, HP на фул, `reviving = true` (без урону `reviveTime` с), клієнт `reviveMob` (Death → Roar → `applyPhase(phases[life-1])`).
5. Адмінка: `TpZone`, `ClearZone` (з життями — переводить боса на наступне життя).

### Етап 6 — Сундуки
- `DropModels/Crate<k>` для кожної зони: модель Lid з Hinge `(0, 1.232, 0.825)`, HingeSign −1, scale 1.1, атрибут `Zone`. Корпус — Plastic + MaterialVariant `Studs`, світні частини — Neon.
- `CrateIcons.IDS[k]` — іконки. Скрипт `crates2/crates.py <zone> [--export]`, рендер `crateicons/render.py` (≈50 с/шт → у фоні через `nohup`).
- Локалізація назв сундуків.

### Етап 7 — Саплаї світу N
1. Копії `SupplyModels/<S..>_W<N>`: та сама форма, палітра світу + неонові акценти, логіка без змін.
2. `SupplyConfig.template(modelName, world)` — вибір варіанту за атрибутом `World`. Використовується в SupplyShopController, SupplySlotsController, SupplyFx, CratePopController. Додати гілку для світу N.
3. SHOP перебудовує тайли на зміну `World`.
4. 2D-атлас іконок `WeaponIcons.SUPPLY_SHEET_W<N>` + `SUPPLY_RECTS_W<N>` (рендер у Blender з дампу деталей, процедурні «студси»: період ≈0.8, квадрат ≈56 %).
5. Не забути: **стенди в `World<N>.SupplyWorkshop<N>`** і **саплаї на прилавку шопу** `World<N>.Spawn.Shop` (перефарбувати, старий колір в атрибут `W1Color`).

### Етап 8 — Адмінка
- `AdminPanel` (ServerStorage.AdminUI): рядок «WORLD N:» з кнопками зон і «PORTAL N» у картці гравця і в ME.
- `AdminService`: `portalStart(N)`, валідація сундуків через `CrateConfig.ALL`.
- Тест: телепорт у 3–4 зони + портали.

### Етап 9 — Ділянки й стенди
- Стенди +10 / +100 / +500 WEAPONS на ділянках світу N: **замінити на зброю світу N** (тір + 35·(N-1)), не перефарбовувати. Ставити через `WeaponDisplay.place` з тим самим yaw і центром над плитою. Світ 2: Slingshot→Plasma Slinger, Musket→Ion Rifle, Pump Shotgun→Plasma Shotgun.

### Етап 9.5 — Паки в SHOP (Starter / Epic / Super)
- Нових Developer Products **не створюємо** (без Robux-продуктів): ті самі `productId` і ціни, але вміст — за світом гравця.
- `ShopConfig.packsFor(world)`: тір зброї + `WorldConfig.offset(world)` (світ 2: 5/9/12 → 40/44/47), гроші × `WorldConfig.cashK(world)`, геми ті самі.
- Starter (one time) — свій прапор на кожен світ: `ShopConfig.packStageKey(world)` → `PackStage` / `PackStage<N>`. **Додати `PackStage<N>` у `DataService.KEYS`**, інакше не збережеться.
- `ShopService.grant` бере пак світу гравця на момент видачі; `ShopController.buildPack` будує картки зі `packsFor(World)` і перебудовує на зміну `World`.
- Тест: World = N → відкрити SHOP (`UIOpen:Fire("Shop")`, картки будуються тільки при відкритті) → назви/тіри/гроші світу N; `WeaponGrant` з тіром світу N ставить зброю на ділянку.

### Етап 10 — Локалізація
- `LocalizationService/MYW_Game`: зброя (звичайно + UPPER), сундуки, `ZONE k`, `WORLD N`, рядки порталу. 15 мов: es pt de fr id tr th ko ja zh-hans ru it uk pl nl.
- `LocPatterns`: правила з номером світу/зони (вставляти після `^TRY ZONE`).

### Етап 11 — Маркетинг
- Обкладинка (новий макс. тір + палка), промпт для генерації «щоб не шакалилася якість».
- Прев'ю івенту: **без тексту**, підлога як на референсі (white checker), **один** найкрасивіший моб великим планом у цікавій позі, зброя дулом у правильний бік, без порталу. Окремо промпт із написом `WORLD N` по центру зверху, об'ємний, як на обкладинці TIER 35.
- Іконка порталу: процедурний рендер → користувач генерує → прибрати фон (flood-fill від країв + чорна обводка 8 px) → upload → `HUDIcons.Portal`.

### Етап 12 — Фінальна перевірка
- Playtest: сундуки світу N (назва, іконка, відкриття), SHOP і туторіал, саплаї, бос із життями, телепорти, перехід між світами туди й назад.
- Чекліст хардкоду (нижче) — все підняти до N.
- Оновити нотатки в сховищі (статус, GDD).

## 3. Хардкод «2 світи» — що грепати

- `math.clamp(... , 1, 2)` — IndexController `viewWorld`.
- `X > 1500` — LeaderboardClient (визначення світу по позиції камери).
- `World2`, `_W2`, `>= 2`, `MAX_WORLD`, `OX[`, `* 35 - 35`.
- `SupplyConfig.template`, `WeaponIcons.getSupply` (`inWorld2`) — зараз тільки «світ ≥ 2 → W2».
- `DevCleanup.DEV_ONLY` — додати `PrefabWorkshop<N>` / `SupplyWorkshop<N>`.
- `SupplyShopController.addShop` — додати `World<N>.Spawn.Shop`.
- `ShopConfig.Packs` напряму (замість `packsFor`), `DataService.KEYS` (`PackStage<N>`).

## 4. Помилки світу 2 і як фіксили

| № | Що сталося | Причина | Фікс / правило |
|---|---|---|---|
| 1 | Тест у Studio перекидав гравця назад | DataStore в Studio вимкнений → активний туторіал | На сервері: `TutorialStep = nil`, `TutorialDone = true`; телепорт через `AdminAction:InvokeServer("TpZone", {zone=k})` з клієнта |
| 2 | Камера в тесті не слухалась | Інший скрипт ставить камеру щокадру | Тестувати через персонажа (TpZone), не через камеру |
| 3 | `require(MobRegistry)` з execute_luau — інший екземпляр | Модуль кешується окремо | Тестувати фейковими подіями `RE:FireClient` |
| 4 | KeyError на назвах матеріалів | Префікс `MYW_` | Зрізати префікс |
| 5 | Рендери падали по таймауту (2 хв) | Довгі цикли | Запускати у фоні `nohup … &` і опитувати лог |
| 6 | Мерехтіння (соти з19, сундук з18, дула T70/T65) | Співплощинні грані | `fix_coplanar`, зсуви 0.02–0.05; низ моделі **не** на y = 0 підлоги (підняти на 0.04–0.06 або втопити) |
| 7 | Дуло запаяне (T57), рукояті/мушка літають (T60, T49) | Помилки геометрії | Рендер кожної зброї до заливки, перевірка отвору й контактів |
| 8 | Магазин/декор не працював на повільному вході | StreamingEnabled | Клієнт: `WaitForChild`, знімок `{cf, size}`, перебудова списків на `ChildAdded/Removed`, базова позиція в атрибуті |
| 9 | Шоп у туторіалі не відкривався | Те саме (EntryZone ще не стрімнувся) | `addShop` чекає `EntryZone`/`Fill` у `task.spawn` |
| 10 | HexCell перевернутий | Імпорт фліпає Z | Ставити з `CFrame.Angles(0, π, 0)` |
| 11 | `Flesh is not a valid member` після LoadAsset | glb-модель має вкладені `*_Node` моделі | `FindFirstChild(name, true)`; `m.WorldPivot = CFrame.new()` перед `ScaleTo` |
| 12 | Сундук лишився в хотбарі після переходу на новий світ | `WorldService.transfer` скидав `Crates_*`, але Tool у Backpack/руці лишався (гравця телепортують, а не респавнять) | У `transfer` видаляти Tool з атрибутом `CrateZone` з Backpack і Character. При новому світі перевірити все, що «показує» атрибути (тули, UI) |
| 13 | Корабель кривий | Нахил (roll) у старої моделі | Перевіряти roll/pitch декору, лишати тільки yaw |
| 14 | Прев'ю івенту відхилене | Текст, портал, зброя не в той бік, забагато мобів | Правила етапу 11 |
| 15 | На стендах світу 2 перефарбована зброя світу 1 | Не замінили моделі | Етап 9: тільки зброя світу N |
| 16 | Забули стенди SupplyWorkshop2 і прилавок шопу | Не в чеклісті | Етап 7.5 |
| 18 | У SHOP світу 2 лишились паки світу 1 (Crossbow / Revolver / Pump Shotgun, $25K…) | Паки не залежали від світу | Етап 9.5: `packsFor(world)` + свій Starter-прапор на світ |
| 17 | Upload відхилено: «not inside approved directory» | Нова папка не в дозволених | Класти файли в існуючі папки сховища (`2D/Icons`, `3D Models/...`) |

## 5. Технічні нотатки

- Studio id: `list_roblox_studios`. Редагування скриптів: execute_luau з `rep(a, b)` (унікальний find/replace) → `assert(loadstring(src))` → `Source = src`.
- Upload: `POST /assets/v1/assets` (groupId 996441586): моделі `model/gltf-binary`, анімації `model/x-rbxm`, картинки `Image` `image/png`. Poll `GET /assets/v1/operations/<id>`, модерація `GET /assets/v1/assets/<id>?readMask=moderationResult`.
- Файл для upload спершу `device_commit_files` у сховище `D:/Roblox Dev/Roblox Dev Obsidian/Roblox Dev/Places/Merge Your Weapon/...`.
- Заміна шаблону: LoadAsset нового → `T = old.CFrame * new.CFrame:Inverse()` по незмінній деталі → копія властивостей → бекап старого в ServerStorage.
