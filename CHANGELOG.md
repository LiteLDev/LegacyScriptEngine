# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.23.4] - 2026-12-10

### Fixed

- Flush pending V8 tasks before destroying Node.js script engines at process exit, so phantom callbacks no longer run against a destroyed engine

## [0.23.3] - 2026-12-08

### Fixed

- Fixed crash caused by leftover command callbacks outliving the Node.js isolate when the server shuts down
- Release the script engine when a plugin fails to load or enable, and clean up pending legacy commands on unload
- Destroy Node.js script engines before their environments and isolates are torn down on process exit

## [0.23.2] - 2026-12-07

### Changed

- Migrated `tooth.json` to `lip.toml` (format 4, lip v0.40.0); every variant now has a server and a client entry
- Removed the `client`, `client_nodejs`, `client_quickjs`, `client_lua` and `client_python` variants: install `#lua`, `#quickjs`, `#nodejs`, `#python` (or the default variant) on both sides
- Removed redundant CleanupHook for Node.js engine to avoid crash when server shutdown

### Fixed

- Device::avgPing now reads data from mCurrentPing because NetherNet doesn't save mAveragePing [#408]

## [0.23.1] - 2026-11-04

### Fixed

- Fixed `logger.setConsole` crash

## [0.23.0] - 2026-11-03

### Added

- LSE will create junction/directory symbol link `plugins` on startup

### Changed

- Adapted to LeviLamina 26.60.*

## [0.22.4] - 2026-10-31

### Fixed

- `afterPlaceBlock` now passes the placed block instead of re-reading the position, which could report air [#402]

## [0.22.3] - 2026-10-11

### Fixed

- Ignore empty string for player.tell to avoid disconnecting [#394]
- `mc.newItem` now checks item type [#393]
- Fixed CommandItem parameter [#396]

## [0.22.2] - 2026-09-21

### Fixed

- Fixed Scoreboad related query API

## [0.22.1] - 2026-09-20

### Changed

- Adapted logger to LeviLamina 26.51.2

## [0.22.0] - 2026-09-18

### Changed

- Adapted to LeviLamina 26.51.*

## [0.21.3] - 2026-09-17

### Changed

- Use I18n::getCurrentLanguage directly in runcmdEx
- Removed useless addUnloadCallback for KVDBClass
- Enter EngineScope in advance in MessageSystem
- Only call LLSECallEventsOnUnload when plugin is under hot unload

## [0.21.2] - 2026-09-15

### Changed

- Added [iListenAttentively](https://github.com/LiteLDev/iListenAttentively) as event library

### Fixed

- Fixed onEndermanTakeBlock

## [0.21.1] - 2026-09-13

### Fixed

- Fixed Player::setBossbar

## [0.21.0] - 2026-09-08

- on onEndermanTakeBlock not available for now

### Changed

- Adapted to LeviLamina 26.40.*

### Fixed

- Fixed money.add log [#390]

## [0.20.0] - 2026-09-06

- on onEndermanTakeBlock not available for now

### Changed

- Adapted to LeviLamina 26.32.*

## [0.19.7] - 2026-08-24

### Added

- Enhanced script error [#385] @xianyubb

### Fixed

- Fixed onBlockInteracted event [#304] @zimuya4153

## [0.19.6] - 2026-07-31

### Fixed

- Fixed the Device::getInputMode @zimuya4153
- Fixed the mc.getAllPlayerUuids's parameters @zimuya4153
- Fixed onServerStarted triggers twice on client
- Fixed error output of plugin enabling on client

## [0.19.5] - 2026-07-27

### Changed

- Bumped LightWebSocketClient to v1.0.3
- Optimized PlayerHelper::getPreviousLevelRequirement

### Fixed

- Fixed the packet read @zimuya4153

## [0.19.4] - 2026-07-27

### Fixed

- Fixed ScoreboardAPI [#378]
- Fixed Player::getTotalExperience [#380]

## [0.19.3] - 2026-07-27

### Fixed

- Fixed Packet::sendToClients/sendToServer @zimuya4153
- Fixed Player::setBossBar @zimuya4153
- Check thread for events on server to avoid crash @ShrBox

## [0.19.2] - 2026-07-08

### Added

- Added `NbtCompound::hasTag(key)` for checking whether a compound contains a
  tag @zimuya4153

### Changed

- Improved NBT parsing and mutation:
  `NBT.parseSNBT(snbt)` now parses scalar and list SNBT values in addition to
  compounds; `NbtCompound::set*` APIs now create missing keys automatically;
  array/object-based NBT builders plus `NbtList::addTag` / `setTag` now accept
  `null` as `EndTag` @zimuya4153
- Renamed the exposed SNBT format enum binding from `SnbtFormatEnumBuilder` to
  `SnbtFormat` @zimuya4153
- Adjusted `toSNBT(space)` formatting so one-argument indented output uses
  partial line-feed formatting @zimuya4153

### Fixed

- Fixed NBT list setter APIs so replacing existing elements no longer fails due
  to stale type checks @zimuya4153
- Fixed byte-list to-object conversion in the NBT JSON bridge @zimuya4153

## [0.19.1] - 2026-07-05

### Added

- Added packet APIs:
  `Packet::sendTo`, `Packet::sendToClients`, `Packet::sendToServer`,
  `Packet` / `LXL_Packet` global aliases @zimuya4153
- Added `BinaryStream` APIs:
  `getReadPointer`, `setReadPointer`, `setData`, `writeBytes`, `readBytes`,
  `writeUuid` @zimuya4153
- Added server APIs:
  `mc.getMotd`, `mc.getOnlinePlayerNum`, `mc.getMaxNumPlayers`,
  `mc.getDimensionId`, `mc.getDimensionName` @zimuya4153
- Added gameplay helpers:
  `en.setCustomName`, `mc.summonMob`, `mc.loadMob`, `it.addCount`,
  `it.removeCount`, `it.setCount`, `system.randomUuid` @zimuya4153
- Added player state APIs:
  `pl.isSwimming`, `pl.isCrawling` @zimuya4153
- Added name access APIs:
  `be.setCustomName`, `be.getCustomName`, `en.getCustomName`,
  `it.getDisplayName` @zimuya4153
- Added player data API:
  `mc.getAllPlayerUuids([isOnlineMode])` for enumerating saved player UUIDs
- Added database API:
  `DBSession::backup(path)` for backing up SQL sessions
- Added `VaillanI18n` API for modifying Minecraft vanilla language data
  @zimuya4153 @xianyubb
- Added `toSNBT([space[,format]])` to all NBT object types @zimuya4153

### Changed

- Improved `BinaryStream`:
  `getData([release])` now returns `ByteBuffer`, does not clear by default, and
  optionally releases data after reading; `createPacket(pktid[,raw])` now
  supports raw packets; scalar `read*` APIs were added; several numeric
  `write*` APIs now accept `String` for BigInt-friendly input
  @zimuya4153
- Improved file and item behavior:
  `File.readFrom(path[,isBinary])` now supports binary reads;
  `File.writeTo(path, text)` now accepts `ByteBuffer`;
  `it.setLore([])` now clears custom lore instead of failing @zimuya4153
- Improved player NBT APIs:
  `mc.getPlayerNbt(uuid)` now returns `Null` when no saved data exists and can
  read online players directly; `mc.setPlayerNbt(uuid, nbt[, forceCreate,
  isOnlineMode])` now supports optional offline record creation; player NBT
  APIs now validate UUID input more strictly @zimuya4153
- Improved NBT serialization:
  `NbtCompound::toSNBT([space[,format]])` now supports explicitly selecting
  `SnbtFormat`; one-argument usage still defaults to `SnbtFormat::ForceQuote`
  @zimuya4153

### Fixed

- Fixed `NbtCompound::setTag` @zimuya4153

## [0.19.0] - 2026-07-04

### Changed

- Adapted to LeviLamina 26.20.*

## [0.18.2] - 2026-04-17

### Fixed

- Fixed deadlock in some cases caused by `loadEngineSnapshot()` @ShrBox

## [0.18.1] - 2026-04-13

### Fixed

- Added `onPlayerCmd` and `onConsoleCmd` event that was accidentally deleted.

## [0.18.0] - 2026-04-07

### Changed

- Supported LeviLamina 26.10.*

## [0.17.13] - 2026-04-07

### Fixed

- Fixed potential permission issue for LegacyCommandAPI

## [0.17.12] - 2026-04-01

### Changed

- Bumped ScriptX to 2026.4.1
- Bumped quickjs-ng to v0.13.0
- Bumped lua to v5.5.0

### Fixed

- Fixed memory leak issue in Python engine [#343]

## [0.17.11] - 2026-04-01

### Changed

- Replaced legacy CommandCompatibleAPI(fake command based on event) with LegacyCommandAPI(real registered command)
- Improved translations

## [0.17.10] - 2026-03-31

### Changed

- Added globalEngineSnapshot to improve performance

## [0.17.9] - 2026-03-30

### Changed

- **Breaking Change**: Exceptions will be thrown to scripts directly when API calls fail, instead of returning null or
  undefined. This may cause some old scripts to break if they don't handle exceptions properly. @zimuya4153 @ShrBox

### Fixed

- Fixed the nbt get @zimuya4153
- Fixed TextPacket [#358] @ShrBox

## [0.17.8] - 2026-03-24

### Fixed

- Fixed the container close event [#294] @zimuya4153
- Fixed Node.js installation for tooth.json in newer version of lip

## [0.17.7] - 2026-03-08

### Changed

- Update 7-zip tooth url in tooth.json

## [0.17.6] - 2026-03-07

### Changed

- Rollbacked LightWebSocketClient to v1.0.1

## [0.17.5] - 2026-02-27

### Fixed

- Fixed crash on stop for Node.js engine
- Fixed item.maxDamage [#349] (#354) @LWenK

## [0.17.4] - 2026-02-24

### Changed

- Bumped LightWebSocketClient to v1.0.2 [#353]

## [0.17.3] - 2026-02-24

### Added

- Added `onPortalTrySpawn` event [#318]/[#306] @yangyangzhong82
- Added `onPortalTrySpawnPigZombie` event @yangyangzhong82
- Added `onDispenseItem` event [#318] @yangyangzhong82

### Fixed

- Fixed crash on stop for Node.js engine

## [0.17.2] - 2026-02-04

### Fixed

- Fixed ScriptEngine lifecycle

## [0.17.1] - 2026-01-27

### Fixed

- Fixed `mc.newItem` [#348]

## [0.17.0] - 2026-01-25

### Added

- Added client support

### Changed

- Supported LeviLamina 1.9.0
- Replace int with CommandPermissionLevel for debugCommandLevel

## [0.17.0-rc.2] - 2026-01-19

### Changed

- Supported LeviLamina 1.8.0-rc.2
- Added client support
- Replace int with CommandPermissionLevel for debugCommandLevel

## [0.16.8] - 2026-01-14

### Added

- Added debugCommandLevel config @ShrBox
- Fixed onLiquidFlow @killcerr

## [0.16.7] - 2026-01-13

### Changed

- Used shared_ptr to manage script::ScriptEngine @ShrBox

## [0.16.6] - 2026-01-13

### Changed

- No need to copy raw pointer of nbt @ShrBox
- Optimized ItemAPI
- Added `std::monostate` to `DB::Any` for preventing some exceptions @ShrBox
- Avoided unnecessary `new` and raw pointer @ShrBox

### Fixed

- Fixed potential memory leak in `_extractValue(RemoteCall::ItemType&& v)` of RemoteCallAPI @ShrBox

## [0.16.5] - 2026-01-12

### Changed

- Stored CommandOutput and CommandOrigin as shared_ptr for asynchronous command processing

## [0.16.4] - 2026-01-12

### Fixed

- Fixed mysql query @ShrBox
- Fixed memory leak in BinaryStream @ShrBox

## [0.16.3] - 2026-01-12

### Changed

- Optimized FileClass constructor @ShrBox
- Optimized SimpleIni creation @ShrBox

### Fixed

- Fixed several potential memory leak issues(FileSystemAPI, InternationalAPI, SystemAPI, IniHelper) @ShrBox

## [0.16.2] - 2026-01-11

### Changed

- Bumped QuickJs-Ng to 0.11.0 @Yushu2606
- Bumped Python to 3.12.10 @Yushu2606

### Fixed

- Fixed data.toMD5 & data.toSHA1 [#339] @ShrBox
- Fixed memory leak in network.httpGet & network.httpPost @ShrBox

## [0.16.1] - 2025-11-12

### Added

- Added the maxCount attribute to the Item class @zimuya4153

### Fixed

- Fixed the Vec3 parameter of the command @zimuya4153
- Fixed the objectificationMoneyHistory function of money [#332] @zimuya4153
- Fixed the Player::giveItem method [#326] @zimuya4153
- Fixed the NbtCompound::toObject method [#315] [#317] @zimuya4153
- Fixed the syntax error output of runcmdEx @zimuya4153
- Fixed the asynchronous output of commands [#322] @zimuya4153
- Fixed the hurt method of the Actor class [#330] @zimuya4153

## [0.16.0] - 2025-11-04

### Changed

- Supported LeviLamina 1.7.0 @ShrBox

## [0.15.0] - 2025-10-04

### Changed

- Supported LeviLamina 1.6.0 @ShrBox
- Removed LegacyParticleAPI

## [0.14.0] - 2025-09-23

### Changed

- Supported LeviLamina 1.5.0 @ShrBox

### Fixed

- Fixed logger.setFile [#323] @ShrBox

## [0.13.2] - 2025-08-07

### Fixed

- Fixed Node engine installation issue
- Fixed the simulated player using Player::getLangCode (#316) @zimuya4153

## [0.13.1] - 2025-07-18

### Fixed

- Fixed 7-zip tooth [#309]
- Fixed mc.getEntities [#310]

## [0.13.0] - 2025-07-15

### Changed

- Supported LeviLamina 1.4.0 @xiaoqch

### Fixed

- Ensured onUnload is invoked prior to engine cleanup @xiaoqch

## [0.12.1] - 2025-07-13

### Added

- Implemented the internal support for event cancellation [#285] @xiaoqch
- Added file version info @xiaoqch

### Changed

- Refactored npm command, revert event commit @xiaoqch

### Fixed

- Fixed entity.setMaxHealth [#291] @xiaoqch
- Fixed onSetArmor, onEffectAdded and onEffectRemoved [#299] @xiaoqch
- Fixed npm command @xiaoqch
- Fixed unload crash [#300] @xiaoqch
- Disabled input in console npm command @xiaoqch
- Fixed old nodejs addon load error [#9] @xiaoqch
- Ensured microtasks are executed automatically [#10] @xiaoqch
- Fixed ll.onUnload [#303] @xiaoqch
- Fixed onServerStarted event for nodejs engine @xiaoqch
- Ensured mods are unloaded when the server stops [#303] @xiaoqch
- Added missing enter scope on mods unload @xiaoqch
- Fixed ll.isRelease @xiaoqch

## [0.12.0] - 2025-06-12

### Added

- Added tooltip support for CustomFormBuilder @xiaoqch

### Changed

- Removed obsolete GUI logic @xiaoqch
- Improved PlayerClass::talkAs (#287) @killcerr

### Fixed

- Fixed Player.transServer @xiaoqch
- Fixed data.toMD5 and data.toSHA1 @xiaoqch
- Fixed simulateLookAt [#278] @ShrBox

## [0.11.3] - 2025-06-03

### Added

- Added onEndermanTakeBlock event [#233] @zimuya4153

## [0.11.2] - 2025-06-01

### Fixed

- Fixed onPlaceBlock [#242] @ShrBox

## [0.11.1] - 2025-05-31

### Added

- Added ll.pluginsRoot and ll.getCurrentPluginInfo apis @xiaoqch

### Changed

- Updated LeviLamina to 1.2.0
- Updated ScriptX to fix v8 backend issue [#277] @ShrBox
- Refactored onAte event (#279) @killcerr

### Fixed

- Fixed compatibility with custom mods directory @xiaoqch
- Fixed ll.getPluginInfo fails to get current plugin info during loading @xiaoqch

## [0.11.0] - 2025-05-20

### Changed

- Refactored GUI API
- Support LeviLamina 1.2.0-rc.2

### Fixed

- Fixed ll.import and ll.export for nodejs engine (#270) @xiaoqch
- Fixed ang.toFacing (#271) @xiaoqch
- Fixed entity.speed and player.speed (#184) @xiaoqch
- Fixed mc.deletePlayerNbt @xiaoqch
- Improved logging in NodeJs plugin loading @xiaoqch
- Fixed return type for invalid dimension in mc.getBlock @xiaoqch

## [0.10.9] - 2025-06-01

### Added

- Added ll.pluginsRoot and ll.getCurrentPluginInfo apis @xiaoqch

### Changed

- Updated ScriptX to fix v8 backend issue [#277] @ShrBox
- Refactored onAte event (#279) @killcerr

### Fixed

- Fixed compatibility with custom mods directory @xiaoqch
- Fixed ll.getPluginInfo fails to get current plugin info during loading @xiaoqch
- Fixed onPlaceBlock [#242] @ShrBox

## [0.10.8] - 2025-05-22

### Changed

- Update LeviLamina to 1.1.2

### Fixed

- Fixed mc.getPlayerScore [#273]
- Fixed network.httpGet [#269]

## [0.10.7] - 2025-05-20

### Fixed

- Fixed ll.import and ll.export for nodejs engine (#270) @xiaoqch
- Fixed ang.toFacing (#271) @xiaoqch
- Fixed entity.speed and player.speed (#184) @xiaoqch
- Fixed mc.deletePlayerNbt @xiaoqch
- Improved logging in NodeJs plugin loading @xiaoqch
- Fixed return type for invalid dimension in mc.getBlock @xiaoqch

## [0.10.6] - 2025-04-27

### Added

- Added Node.js backend esm support (#268) @engsr6982

### Fixed

- Fixed Direction enum @xiaoqch

## [0.10.5] - 2025-04-13

### Fixed

- Fixe param of onBlockExploded event callback [#264] @xiaoqch

## [0.10.4] - 2025-04-12

### Fixed

- Fixed mc.getBlock [#261] @xiaoqch

## [0.10.3] - 2025-03-23

### Fixed

- Fixed plugin executeOnModUnload @zimuya4153
- Fixed output of plugin load error @xiaoqch
- Fixed system.cmd and system.newProcess callback [#258] @xiaoqch

## [0.10.2] - 2025-03-16

### Changed

- Synced [ScriptX](https://github.com/LiteLDev/ScriptX) with upstream
- Delay onServerStarted for 1 tick to fix compatibility with old plugins(e.g. LLSE-FakePlayer)
- Show error when loading plugins failed [#240] @xiaoqch

### Fixed

- Fixed DefaultDataLoadHelper

## [0.10.0] - 2025-03-14

### Changed

- Upgrade tooth.json to manifest v3

### Fixed

- Fixed HttpServer crash [#249] @xiaoqch
- Fixed mc.getBlock [#252] @xiaoqch
- Fixed Player.setCurrentExperience [#243] @xiaoqch
- Fixed getAllTags [#251] @ShrBox

## [0.10.0-rc.2] - 2025-03-02

### Fixed

- Fixed onNpcCmd event
- Use coro for delay command registration instead of ServerStartedEvent to fix command registration in onServerStarted
  event

## [0.10.0-rc.1] - 2025-03-01

### Changed

- Adapted to LeviLamina 1.1.0(MCBE 1.21.60.10)
- Disabled onNpcCmd temporarily because it is broken
- Not delay onServerStartedEvent and command registration for compatibility with LeviStone

## [0.9.7] - 2025-02-10

### Added

- Added more block for onRedStoneUpdate [#212]

### Fixed

- Fixed debug command output
- Fixed Player::talkAs & talkTo
- Fixed onMobHurt [#236]
- Fixed onEffectRemoved not triggered when effects are removed manually

## [0.9.6] - 2025-02-07

### Added

- Added `ll.onUnload` [#227]
- Added onNpcCmd [#226]
- Added onEffectAdded/Updated/Removed
- Added onEntityTransformation

### Changed

- Make version related api show LSE version instead of LeviLamina version

### Fixed

- Fixed onPlayerInteractEntity [#231]
- Fixed onEntityExplode [#225]

## [0.9.5] - 2025-02-04

### Added

- Added some api and event [#220]

### Changed

- Updated translation
- Updated lightwebsocketclient [#221]

### Fixed

- Fixed onAte event [#222] (#223)

## [0.9.4] - 2025-02-02

### Changed

- Disabled LLSECallEventsOnHotUnload when server stops

### Fixed

- Fixed setTimeout can't be cancelled [#219]
- Fixed crash on unload

## [0.9.3] - 2025-01-30

### Fixed

- Fixed Player::clearItem [#216]

## [0.9.2] - 2025-01-29

### Fixed

- Removed redundant endl in ColorLog
- Add missing destroy engine when load failed
- Fixed Player/Entity::getBlockFromViewVector [#214]
- Fixed Player/Entity::isOnHotBlock
- Fixed Player::setAbility [#213]
- Fixed Logger::setLogLevel & ColorLog
- Fixed debug engine's logger
- Fixed npm executing [#204]

## [0.9.1] - 2025-01-26

### Fixed

- Fix issue of preRelease in registerPlugin

## [0.9.0] - 2025-01-25

### Added

- Implemented Logger::setTitle
- Added mysql support except for Node.js engine
- Add FormCancelReason for GuiAPI
- Implemented registerPlugin for old plugins

### Fixed

- Fix setAbility
- Fix runtime command warning
- Add missing stacktrace in catch
- Add missing LLSECallEventsOnHotUnload and fix unload

## [0.9.0-rc.5] - 2025-01-15

### Fixed

- Add missing condition for onContainerChange
- Fix onFarmLandDecay cancellation
- Fix processConsolePipCmd [#208]
- Fix NodeJs engine disabling

## [0.9.0-rc.4] - 2025-01-13

### Changed

- Find modules in python engine's directory

### Fixed

- Fix playerInfo not launch [#206]
- Fix plugin reload [#207]

## [0.9.0-rc.3] - 2025-01-12

### Changed

- Support LeviLamina 1.0.0-rc.3

## [0.9.0-rc.2] - 2025-01-10

### Fixed

- Fix command compatibility
- Fix System::cmd and System::newProcess [#203]
- Fix npm & pip command

## [0.9.0-rc.1] - 2025-01-09

### Changed

- Support LeviLamina 1.0.0-rc.2
- Replace QuickJs with QuickJs-Ng v0.8.0
- Upgrade Lua to v5.4.7
- Upgrade NodeJs to v22.12.0
- Upgrade Python to v3.12.8
- Refactor command api

## [0.8.20] - 2024-12-01

### Fixed

- Fix setGameMode
- Fix clearItem [#186]

## [0.8.19] - 2024-08-23

### Changed

- Remove NativeAPI completely

### Fixed

- Fix LLSECallEventsOnHotLoad's position
- Fix Entity::teleport with 2 argument

## [0.8.18] - 2024-08-12

### Fixed

- Fix onMobHurt [#157]

## [0.8.17] - 2024-08-10

### Fixed

- Add valid check for Entity

## [0.8.16] - 2024-08-10

### Fixed

- Fix EntityAPI completely [#157]

## [0.8.15] - 2024-08-09

### Changed

- Refactoring PlayerAPI & EntityAPI & DeviceAPI
- Refactoring ItemAPI

## [0.8.14] - 2024-08-08

### Fixed

- Fix NbtAPI constructor [#160]

## [0.8.13] - 2024-08-08

### Added

- Add uuid support for `mc.getPlayer()`
- Add new PlayerInfo API

### Fixed

- Fix simulateLookAt [#146]

## [0.8.12] - 2024-08-07

### Fixed

- Fix bugs related to Nbt ownership

## [0.8.11] - 2024-08-07

### Changed

- Refactoring DeviceAPI to prevent crash

### Fixed

- Add missing Logger::setPlayer

## [0.8.10] - 2024-08-06

### Fixed

- Fix Entity::toPlayer

## [0.8.9] - 2024-08-05

### Changed

- Refactoring PlayerAPI

### Fixed

- Fix onMobHurt crash
- Fix DefaultDataLoadHelper

## [0.8.8] - 2024-08-05

### Fixed

- Fix setNbt bug
- Refactor MoreGlobal
- Fix a critical issue in 0.8.7

## [0.8.7] - 2024-08-04

### Changed

- Adapt to LeviLamina 0.13.5
- Remove useless output
- Remove useless translation
- Refactor translation

## [0.8.6] - 2024-08-03

### Fixed

- Fix onMobHurt exception [#157]

## [0.8.5] - 2024-07-29

### Changed

- Downgrade cpp-httplib
- Refactoring some confusing code
- Remove useless package for python engine

### Fixed

- Fix exception message in NbtCompoundClass::constructor
- Fix onMobHurt [#154]
- Fix Entity::hurt [#153]

## [0.8.4] - 2024-07-24

### Changed

- Adapt to LeviLamina 0.13.4

## [0.8.3] - 2024-07-14

### Fixed

- Fix Entity::hurt [#152]
- Fix trident consumption for onSpawnProjectile [#143]

## [0.8.2] - 2024-07-12

### Fixed

- Fix onLiquidFlow's behavior
- Fix player attribute setter (#149)

## [0.8.1] - 2024-06-23

### Fixed

- Fix reduceExperience [#145]
- Fix ScoreboardAPI [#84]

## [0.8.0] - 2024-06-18

### Added

- Adapt to LeviLamina 0.13.x

## [0.7.12] - 2024-05-22

### Fixed

- Fix onPistonTryPush & onPistonPush [#137]

## [0.7.11] - 2024-05-11

### Fixed

- Fix unload [#134]

## [0.7.10] - 2024-05-09

### Changed

- Allow nodejs engine unload

### Fixed

- Fix transMoney
- Fix nodejs engine in Non-English directory

## [0.7.9] - 2024-05-07

### Changed

- Not create manifest.json when migrating if it exists
- Add compability for mc.explode

### Fixed

- Fix block.name [#130]
- Fix getAllPluginInfo [#128]

## [0.7.8] - 2024-05-04

### Fixed

- Fix HttpServer
- Make FileSystemAPI supports utf-8

## [0.7.7] - 2024-05-03

### Fixed

- Fix [#123]

## [0.7.6] - 2024-05-02

### Changed

- Remove error log in some api

## [0.7.5] - 2024-05-02

### Added

- Add missing hopper events [#88]

### Changed

- Replace SimulatedPlayer::create

### Fixed

- Fix unexpected situation of onMobDie
- Fix some stupid exception process

## [0.7.4] - 2024-05-02

### Changed

- Make onPlaceBlock returning placing face

### Fixed

- Fix truePos pre calculation
- Fix onProjectileHitBlock & onProjectileHitEntity [#108]
- Fix mc.explode [#111]

## [0.7.3] - 2024-05-01

### Fixed

- Fix getRespawnPosition [#115]
- Fix onDropItem [#110]

## [0.7.2] - 2024-04-29

### Fixed

- Fix output of runcmdEx not integrity

## [0.7.1] - 2024-04-29

### Changed

- Disable unload in node engine

### Fixed

- Fix PluginManager's error

## [0.7.0] - 2024-04-28

### Changed

- Adapt to LeviLamina 0.12.x

## [0.6.4] - 2024-04-21

### Fixed

- Fix NetworkAPI's callback
- Enlarge NewProcess's buffer [#48]

## [0.6.3] - 2024-04-20

### Added

- Add onConsumeTotem [#104]
- Add onSetArmor [#95]
- Add onProjectileHitEntity & onProjectileHitBlock [#87]

### Changed

- Set snbt format to ForceQuote in toSNBT

### Fixed

- Fix NetworkPacket [#50]

## [0.6.2] - 2024-04-14

### Fixed

- Fix [#101] [#102]

## [0.6.1] - 2024-04-13

### Fixed

- Fix clearItem [#100]
- Fix getEnderChest [#99]

## [0.6.0] - 2024-04-13

### Fixed

- Support deferred command registration [#35]
- Fix `mc.getStructure` [#97]

## [0.5.4] - 2024-04-08

### Fixed

- Fix getPlayerNbt [#94]
- Fix offline setPlayerNbt

## [0.5.3] - 2024-04-05

### Fixed

- Add default value process into Entity::hurt [#91]
- Fix setScale [#92]

## [0.5.2] - 2024-03-28

### Fixed

- Fix [#79] [#80] [#81] [#82]

## [0.5.1] - 2024-03-27

### Changed

- Support LeviLamina 0.10.x
- Add judgement in getEnderChest

### Fixed

- Fix [#76]

## [0.4.15] - 2024-03-24

### Fixed

- Fix APIs about plugins [#72] [#73] [#74]

## [0.4.14] - 2024-03-18

### Changed

- Support LeviLamina 0.9.5

## [0.4.13] - 2024-03-15

### Fixed

- Fix economy related events
- Fix some events cancelled wrongly

## [0.4.12] - 2024-03-15

### Added

- Add onUseBucketPlace & onUseBucketTake [#70]

### Changed

- Make event's behavior match LLSE

### Fixed

- Fix setInterval [#71]

## [0.4.11] - 2024-03-14

### Fixed

- Fix some api about create directory

## [0.4.10] - 2024-03-14

### Changed

- Support LeviLamina 0.9.3

### Fixed

- Fix `setTimeout` dead lock completely

## [0.4.8] - 2024-03-10

### Fixed

- Fix `setTimeout` dead lock problem

## [0.4.7] - 2024-03-10

### Added

- Add onPlayerPullFishingHook
- Add onScoreChanged

## [0.4.6] - 2024-03-10

### Added

- Add python & nodejs support (#62)

### Fixed

- Fix some scoreboard api (#60)

## [0.4.3] - 2024-03-03

### Added

- Add seh translator

### Fixed

- Fix getAllTags (#56)
- Fix return value of runcmdEx [#54]
- Fix HttpServer exception [#53]
- Fix an error in Player::getAllItems
- Fix uncaught exception while loading plugins
- Fix Player::clearItem

## [0.4.2] - 2024-03-02

### Added

- Add Device::inputMode

### Fixed

- Fix Player::serverAddress [#52]

## [0.4.1] - 2024-02-25

### Fixed

- Fix getLastDeathPos [#45]
- Fix Player::talkAs [#47]
- Fix Player::setBossBar [#49]

## [0.4.0] - 2024-02-24

### Changed

- Support LeviLamina 0.9.x

### Fixed

- Fix [#43]
- Fix [#44]
- Fix [#45]
- Fix [#37]
- Fix [#31]

## [0.3.2] - 2024-02-23

### Changed

- Refactor plugin manager

## [0.3.1] - 2024-02-21

### Fixed

- Fix player score API (#36)

## [0.3.0] - 2024-02-13

### Added

- Support LeviLamina 0.8.x

### Fixed

- Fix `Player::talkAs`
- Fix Chinese path related problems
- Fix an error in `onMobSpawned`

## [0.2.4] - 2024-02-08

### Fixed

- Fix onCmdBlockExecute

## [0.2.2] - 2024-02-06

### Fixed

- Fix runcmdEx error when command has no output

## [0.2.1] - 2024-02-06

### Fixed

- Fix endless loop

## [0.2.0] - 2024-02-06

### Added

- Support LeviLamina 0.7.x

### Fixed

- Fix Device::getIP

## [0.1.6] - 2024-02-05

### Fixed

- Fix a logic error while migrating old plugins

## [0.1.5] - 2024-02-05

### Fixed

- Fix some error while migrating old plugins

## [0.1.4] - 2024-02-05

### Added

- First release.

[#9]: https://github.com/LiteLDev/LegacyScriptEngine/issues/9
[#10]: https://github.com/LiteLDev/LegacyScriptEngine/issues/10
[#31]: https://github.com/LiteLDev/LegacyScriptEngine/issues/31
[#35]: https://github.com/LiteLDev/LegacyScriptEngine/issues/35
[#37]: https://github.com/LiteLDev/LegacyScriptEngine/issues/37
[#43]: https://github.com/LiteLDev/LegacyScriptEngine/issues/43
[#44]: https://github.com/LiteLDev/LegacyScriptEngine/issues/44
[#45]: https://github.com/LiteLDev/LegacyScriptEngine/issues/45
[#47]: https://github.com/LiteLDev/LegacyScriptEngine/issues/47
[#48]: https://github.com/LiteLDev/LegacyScriptEngine/issues/48
[#49]: https://github.com/LiteLDev/LegacyScriptEngine/issues/49
[#50]: https://github.com/LiteLDev/LegacyScriptEngine/issues/50
[#52]: https://github.com/LiteLDev/LegacyScriptEngine/issues/52
[#53]: https://github.com/LiteLDev/LegacyScriptEngine/issues/53
[#54]: https://github.com/LiteLDev/LegacyScriptEngine/issues/54
[#70]: https://github.com/LiteLDev/LegacyScriptEngine/issues/70
[#71]: https://github.com/LiteLDev/LegacyScriptEngine/issues/71
[#72]: https://github.com/LiteLDev/LegacyScriptEngine/issues/72
[#73]: https://github.com/LiteLDev/LegacyScriptEngine/issues/73
[#74]: https://github.com/LiteLDev/LegacyScriptEngine/issues/74
[#76]: https://github.com/LiteLDev/LegacyScriptEngine/issues/76
[#79]: https://github.com/LiteLDev/LegacyScriptEngine/issues/79
[#80]: https://github.com/LiteLDev/LegacyScriptEngine/issues/80
[#81]: https://github.com/LiteLDev/LegacyScriptEngine/issues/81
[#82]: https://github.com/LiteLDev/LegacyScriptEngine/issues/82
[#84]: https://github.com/LiteLDev/LegacyScriptEngine/issues/84
[#87]: https://github.com/LiteLDev/LegacyScriptEngine/issues/87
[#88]: https://github.com/LiteLDev/LegacyScriptEngine/issues/88
[#91]: https://github.com/LiteLDev/LegacyScriptEngine/issues/91
[#92]: https://github.com/LiteLDev/LegacyScriptEngine/issues/92
[#94]: https://github.com/LiteLDev/LegacyScriptEngine/issues/94
[#95]: https://github.com/LiteLDev/LegacyScriptEngine/issues/95
[#97]: https://github.com/LiteLDev/LegacyScriptEngine/issues/97
[#99]: https://github.com/LiteLDev/LegacyScriptEngine/issues/99
[#100]: https://github.com/LiteLDev/LegacyScriptEngine/issues/100
[#101]: https://github.com/LiteLDev/LegacyScriptEngine/issues/101
[#102]: https://github.com/LiteLDev/LegacyScriptEngine/issues/102
[#104]: https://github.com/LiteLDev/LegacyScriptEngine/issues/104
[#108]: https://github.com/LiteLDev/LegacyScriptEngine/issues/108
[#110]: https://github.com/LiteLDev/LegacyScriptEngine/issues/110
[#111]: https://github.com/LiteLDev/LegacyScriptEngine/issues/111
[#115]: https://github.com/LiteLDev/LegacyScriptEngine/issues/115
[#123]: https://github.com/LiteLDev/LegacyScriptEngine/issues/123
[#128]: https://github.com/LiteLDev/LegacyScriptEngine/issues/128
[#130]: https://github.com/LiteLDev/LegacyScriptEngine/issues/130
[#134]: https://github.com/LiteLDev/LegacyScriptEngine/issues/134
[#137]: https://github.com/LiteLDev/LegacyScriptEngine/issues/137
[#143]: https://github.com/LiteLDev/LegacyScriptEngine/issues/143
[#145]: https://github.com/LiteLDev/LegacyScriptEngine/issues/145
[#146]: https://github.com/LiteLDev/LegacyScriptEngine/issues/146
[#152]: https://github.com/LiteLDev/LegacyScriptEngine/issues/152
[#153]: https://github.com/LiteLDev/LegacyScriptEngine/issues/153
[#154]: https://github.com/LiteLDev/LegacyScriptEngine/issues/154
[#157]: https://github.com/LiteLDev/LegacyScriptEngine/issues/157
[#160]: https://github.com/LiteLDev/LegacyScriptEngine/issues/160
[#186]: https://github.com/LiteLDev/LegacyScriptEngine/issues/186
[#203]: https://github.com/LiteLDev/LegacyScriptEngine/issues/203
[#204]: https://github.com/LiteLDev/LegacyScriptEngine/issues/204
[#206]: https://github.com/LiteLDev/LegacyScriptEngine/issues/206
[#207]: https://github.com/LiteLDev/LegacyScriptEngine/issues/207
[#208]: https://github.com/LiteLDev/LegacyScriptEngine/issues/208
[#212]: https://github.com/LiteLDev/LegacyScriptEngine/issues/212
[#213]: https://github.com/LiteLDev/LegacyScriptEngine/issues/213
[#214]: https://github.com/LiteLDev/LegacyScriptEngine/issues/214
[#216]: https://github.com/LiteLDev/LegacyScriptEngine/issues/216
[#219]: https://github.com/LiteLDev/LegacyScriptEngine/issues/219
[#220]: https://github.com/LiteLDev/LegacyScriptEngine/issues/220
[#221]: https://github.com/LiteLDev/LegacyScriptEngine/issues/221
[#222]: https://github.com/LiteLDev/LegacyScriptEngine/issues/222
[#225]: https://github.com/LiteLDev/LegacyScriptEngine/issues/225
[#226]: https://github.com/LiteLDev/LegacyScriptEngine/issues/226
[#227]: https://github.com/LiteLDev/LegacyScriptEngine/issues/227
[#231]: https://github.com/LiteLDev/LegacyScriptEngine/issues/231
[#233]: https://github.com/LiteLDev/LegacyScriptEngine/issues/233
[#236]: https://github.com/LiteLDev/LegacyScriptEngine/issues/236
[#240]: https://github.com/LiteLDev/LegacyScriptEngine/issues/240
[#242]: https://github.com/LiteLDev/LegacyScriptEngine/issues/242
[#243]: https://github.com/LiteLDev/LegacyScriptEngine/issues/243
[#249]: https://github.com/LiteLDev/LegacyScriptEngine/issues/249
[#251]: https://github.com/LiteLDev/LegacyScriptEngine/issues/251
[#252]: https://github.com/LiteLDev/LegacyScriptEngine/issues/252
[#258]: https://github.com/LiteLDev/LegacyScriptEngine/issues/258
[#261]: https://github.com/LiteLDev/LegacyScriptEngine/issues/261
[#264]: https://github.com/LiteLDev/LegacyScriptEngine/issues/264
[#269]: https://github.com/LiteLDev/LegacyScriptEngine/issues/269
[#273]: https://github.com/LiteLDev/LegacyScriptEngine/issues/273
[#277]: https://github.com/LiteLDev/LegacyScriptEngine/issues/277
[#278]: https://github.com/LiteLDev/LegacyScriptEngine/issues/278
[#285]: https://github.com/LiteLDev/LegacyScriptEngine/issues/285
[#291]: https://github.com/LiteLDev/LegacyScriptEngine/issues/291
[#294]: https://github.com/LiteLDev/LegacyScriptEngine/issues/294
[#299]: https://github.com/LiteLDev/LegacyScriptEngine/issues/299
[#300]: https://github.com/LiteLDev/LegacyScriptEngine/issues/300
[#303]: https://github.com/LiteLDev/LegacyScriptEngine/issues/303
[#304]: https://github.com/LiteLDev/LegacyScriptEngine/issues/304
[#306]: https://github.com/LiteLDev/LegacyScriptEngine/issues/306
[#309]: https://github.com/LiteLDev/LegacyScriptEngine/issues/309
[#310]: https://github.com/LiteLDev/LegacyScriptEngine/issues/310
[#315]: https://github.com/LiteLDev/LegacyScriptEngine/issues/315
[#317]: https://github.com/LiteLDev/LegacyScriptEngine/issues/317
[#318]: https://github.com/LiteLDev/LegacyScriptEngine/issues/318
[#322]: https://github.com/LiteLDev/LegacyScriptEngine/issues/322
[#323]: https://github.com/LiteLDev/LegacyScriptEngine/issues/323
[#326]: https://github.com/LiteLDev/LegacyScriptEngine/issues/326
[#330]: https://github.com/LiteLDev/LegacyScriptEngine/issues/330
[#332]: https://github.com/LiteLDev/LegacyScriptEngine/issues/332
[#339]: https://github.com/LiteLDev/LegacyScriptEngine/issues/339
[#343]: https://github.com/LiteLDev/LegacyScriptEngine/issues/343
[#348]: https://github.com/LiteLDev/LegacyScriptEngine/issues/348
[#349]: https://github.com/LiteLDev/LegacyScriptEngine/issues/349
[#353]: https://github.com/LiteLDev/LegacyScriptEngine/issues/353
[#358]: https://github.com/LiteLDev/LegacyScriptEngine/issues/358
[#378]: https://github.com/LiteLDev/LegacyScriptEngine/issues/378
[#380]: https://github.com/LiteLDev/LegacyScriptEngine/issues/380
[#385]: https://github.com/LiteLDev/LegacyScriptEngine/issues/385
[#390]: https://github.com/LiteLDev/LegacyScriptEngine/issues/390
[#393]: https://github.com/LiteLDev/LegacyScriptEngine/issues/393
[#394]: https://github.com/LiteLDev/LegacyScriptEngine/issues/394
[#396]: https://github.com/LiteLDev/LegacyScriptEngine/issues/396
[#402]: https://github.com/LiteLDev/LegacyScriptEngine/issues/402
[#408]: https://github.com/LiteLDev/LegacyScriptEngine/issues/408

[Unreleased]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.23.4...HEAD
[0.23.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.23.3...v0.23.4
[0.23.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.23.2...v0.23.3
[0.23.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.23.1...v0.23.2
[0.23.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.23.0...v0.23.1
[0.23.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.22.4...v0.23.0
[0.22.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.22.3...v0.22.4
[0.22.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.22.2...v0.22.3
[0.22.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.22.1...v0.22.2
[0.22.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.22.0...v0.22.1
[0.22.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.21.3...v0.22.0
[0.21.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.21.2...v0.21.3
[0.21.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.21.1...v0.21.2
[0.21.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.21.0...v0.21.1
[0.21.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.20.0...v0.21.0
[0.20.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.7...v0.20.0
[0.19.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.6...v0.19.7
[0.19.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.5...v0.19.6
[0.19.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.4...v0.19.5
[0.19.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.3...v0.19.4
[0.19.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.2...v0.19.3
[0.19.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.1...v0.19.2
[0.19.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.19.0...v0.19.1
[0.19.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.18.2...v0.19.0
[0.18.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.18.1...v0.18.2
[0.18.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.18.0...v0.18.1
[0.18.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.13...v0.18.0
[0.17.13]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.12...v0.17.13
[0.17.12]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.11...v0.17.12
[0.17.11]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.10...v0.17.11
[0.17.10]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.9...v0.17.10
[0.17.9]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.8...v0.17.9
[0.17.8]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.7...v0.17.8
[0.17.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.6...v0.17.7
[0.17.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.5...v0.17.6
[0.17.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.4...v0.17.5
[0.17.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.3...v0.17.4
[0.17.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.2...v0.17.3
[0.17.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.1...v0.17.2
[0.17.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.0...v0.17.1
[0.17.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.17.0-rc.2...v0.17.0
[0.17.0-rc.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.8...v0.17.0-rc.2
[0.16.8]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.7...v0.16.8
[0.16.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.6...v0.16.7
[0.16.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.5...v0.16.6
[0.16.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.4...v0.16.5
[0.16.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.3...v0.16.4
[0.16.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.2...v0.16.3
[0.16.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.1...v0.16.2
[0.16.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.16.0...v0.16.1
[0.16.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.15.0...v0.16.0
[0.15.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.14.0...v0.15.0
[0.14.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.13.2...v0.14.0
[0.13.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.13.1...v0.13.2
[0.13.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.13.0...v0.13.1
[0.13.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.12.1...v0.13.0
[0.12.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.12.0...v0.12.1
[0.12.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.11.3...v0.12.0
[0.11.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.11.2...v0.11.3
[0.11.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.11.1...v0.11.2
[0.11.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.11.0...v0.11.1
[0.11.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.9...v0.11.0
[0.10.9]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.8...v0.10.9
[0.10.8]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.7...v0.10.8
[0.10.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.6...v0.10.7
[0.10.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.5...v0.10.6
[0.10.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.4...v0.10.5
[0.10.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.3...v0.10.4
[0.10.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.2...v0.10.3
[0.10.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.0...v0.10.2
[0.10.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.0-rc.2...v0.10.0
[0.10.0-rc.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.10.0-rc.1...v0.10.0-rc.2
[0.10.0-rc.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.7...v0.10.0-rc.1
[0.9.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.6...v0.9.7
[0.9.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.5...v0.9.6
[0.9.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.4...v0.9.5
[0.9.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.3...v0.9.4
[0.9.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.2...v0.9.3
[0.9.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.1...v0.9.2
[0.9.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.0-rc.5...v0.9.0
[0.9.0-rc.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.0-rc.4...v0.9.0-rc.5
[0.9.0-rc.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.0-rc.3...v0.9.0-rc.4
[0.9.0-rc.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.0-rc.2...v0.9.0-rc.3
[0.9.0-rc.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.9.0-rc.1...v0.9.0-rc.2
[0.9.0-rc.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.20...v0.9.0-rc.1
[0.8.20]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.19...v0.8.20
[0.8.19]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.18...v0.8.19
[0.8.18]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.17...v0.8.18
[0.8.17]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.16...v0.8.17
[0.8.16]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.15...v0.8.16
[0.8.15]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.14...v0.8.15
[0.8.14]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.13...v0.8.14
[0.8.13]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.12...v0.8.13
[0.8.12]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.11...v0.8.12
[0.8.11]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.10...v0.8.11
[0.8.10]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.9...v0.8.10
[0.8.9]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.8...v0.8.9
[0.8.8]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.7...v0.8.8
[0.8.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.6...v0.8.7
[0.8.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.5...v0.8.6
[0.8.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.4...v0.8.5
[0.8.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.3...v0.8.4
[0.8.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.2...v0.8.3
[0.8.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.1...v0.8.2
[0.8.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.8.0...v0.8.1
[0.8.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.12...v0.8.0
[0.7.12]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.11...v0.7.12
[0.7.11]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.10...v0.7.11
[0.7.10]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.9...v0.7.10
[0.7.9]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.8...v0.7.9
[0.7.8]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.7...v0.7.8
[0.7.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.6...v0.7.7
[0.7.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.5...v0.7.6
[0.7.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.4...v0.7.5
[0.7.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.3...v0.7.4
[0.7.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.2...v0.7.3
[0.7.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.6.4...v0.7.0
[0.6.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.6.3...v0.6.4
[0.6.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.6.2...v0.6.3
[0.6.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.6.1...v0.6.2
[0.6.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.5.4...v0.6.0
[0.5.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.5.3...v0.5.4
[0.5.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.5.2...v0.5.3
[0.5.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.5.1...v0.5.2
[0.5.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.15...v0.5.1
[0.4.15]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.14...v0.4.15
[0.4.14]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.13...v0.4.14
[0.4.13]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.12...v0.4.13
[0.4.12]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.11...v0.4.12
[0.4.11]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.10...v0.4.11
[0.4.10]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.8...v0.4.10
[0.4.8]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.7...v0.4.8
[0.4.7]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.6...v0.4.7
[0.4.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.3...v0.4.6
[0.4.3]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.2...v0.4.3
[0.4.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.1...v0.4.2
[0.4.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.3.2...v0.4.0
[0.3.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.2.4...v0.3.0
[0.2.4]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.2.2...v0.2.4
[0.2.2]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.1.6...v0.2.0
[0.1.6]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.1.5...v0.1.6
[0.1.5]: https://github.com/LiteLDev/LegacyScriptEngine/compare/v0.1.4...v0.1.5
[0.1.4]: https://github.com/LiteLDev/LegacyScriptEngine/releases/tag/v0.1.4
