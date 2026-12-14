# Changelog

## Unreleased

## v0.9.86 - 2026-12-14

### Changed

- Remove the redundant description from the device-management options menu.

### Tests

- Verify the options menu has no redundant description in every supported language.

## v0.9.85 - 2026-12-14

### Changed

- Replace the device-management operation dropdown with a directly visible, alphabetically sorted options menu.

### Tests

- Verify the options menu and its add, edit, remove, and group-action routes.

## v0.9.84 - 2026-12-14

### Changed

- Use singular alarm control panel labels in the alarm-system profile translations.
- Give unit, component, and combined coverage GitHub Actions jobs distinct names.

### Fixed

- Convert floating-point supported-feature values to integers before creating fan, media-player, and vacuum feature flags.

### Tests

- Verify singular alarm control panel labels across supported languages.
- Verify proxy feature flags are handled when source attributes are floating-point values.

## v0.9.83 - 2026-12-13

### Changed

- Use the shared `_ham_proxy` suffix for all native-domain wrappers and the HAM control-switch entity ID, while preserving their unique IDs and existing registered entity IDs.

### Tests

- Verify native-domain wrappers and the control-switch entity use `_ham_proxy` for new IDs and retain existing IDs.

## v0.9.82 - 2026-12-13

### Changed

- Use the shared `_ham_proxy` entity ID suffix for all native-domain wrappers while preserving their unique IDs and existing registered entity IDs.

### Tests

- Verify native-domain wrappers use the shared suffix for new entity IDs and retain existing IDs.

## v0.9.81 - 2026-12-13

### Changed

- Always represent visible source entities with HAM-owned entities, without changing source registry associations.
- Remove the `(HAM Proxy)` suffix from translated entity names while preserving registered entity IDs.
- Do not migrate or automatically clean up source associations made by older versions.

### Fixed

- Do not raise a Repairs warning for an `unknown` media-player source, which can be expected for IR-controlled devices without state feedback. Missing or `unavailable` media-player entities still raise a warning.
- Use class-specific entity IDs for opening states and `_shutter_state` for shutter state, instead of internal detector keys.

### Tests

- Verify source entity associations remain unchanged when configuring, reloading, and unloading appliances.
- Verify translated entity names do not contain the `(HAM Proxy)` suffix.
- Verify unknown media-player states clear or avoid Repairs issues, while unavailable and missing sources still raise them.
- Verify opening and shutter state entity IDs describe their displayed meaning.

## v0.9.80 - 2026-12-09

### Changed

- Translate standard alarm state labels in Home Assistant while retaining canonical state values for automations.
- Add local and shared alarm-arming actions for alarm-control-panel profiles, triggered when the panel enters `arming`.

### Tests

- Verify translated alarm-state labels in English, Spanish, and Catalan while the entity retains the original state value.
- Verify arming actions fire on panel transitions, remain silent on initial state, and run shared actions before local actions.

## v0.9.79 - 2026-12-09

### Changed

- Add a native, controllable alarm panel proxy to the managed device when the source already belongs to another device, preserving the original association. Unassigned panels continue to be associated directly.

### Tests

- Verify panel proxy visibility, state and supported controls, forwarded commands, source association, translations, and the 95% combined coverage gate.

## v0.9.78 - 2026-12-09

### Added

- Add the Security group with alarm profiles based on a switch or an `alarm_control_panel`, armed-state and duration sensors, and armed/disarmed/triggered actions.

### Changed

- Associate an unassigned native alarm control panel with its managed alarm device while preserving any existing device association and avoiding a proxy.

### Tests

- Verify alarm state transitions, actions, panel source association, profile CRUD, translations, and the 95% combined coverage gate.

## v0.9.77 - 2026-12-07

### Fixed

- Name associated shutter cover proxies according to their shutter role, even when the source has no cover device class.

### Tests

- Verify an associated shutter proxy uses the translated shutter name and preserves its source entity association.

## v0.9.76 - 2026-12-07

### Fixed

- Assign the appropriate Home Assistant binary-sensor device classes to openings and always expose a window's primary contact through a `window`-class HAM proxy, preserving the original source.

### Tests

- Verify window proxies retain their `window` class for unassigned sources and migrate sources previously attached directly to the HAM device.

## v0.9.75 - 2026-12-02

### Fixed

- Generate entity IDs from the configured appliance name and English capability instead of exposing the appliance UUID.

## v0.9.74 - 2026-12-02

### Changed

- Generate English entity IDs for newly registered HAM entities independently of the interface language, while preserving existing IDs without migrations.

### Tests

- Verify entity IDs remain stable across supported interface languages and existing registered IDs are preserved.

## v0.9.73 - 2026-11-29

### Changed

- Limit configurable power thresholds to 0–20,000 W and repeat counts to 0–100.
- Use the current Home Assistant Marketplace name in installation documentation while retaining legacy HACS instructions for older Home Assistant versions.

### Tests

- Verify selector limits and reject values beyond the configured thresholds.

## v0.9.72 - 2026-11-23

### Changed

- Always name the HAM power wrapper **Current Power** and never mark it as a `(HAM Proxy)`, regardless of the source's registry or device association.

### Tests

- Verify consistent power naming and preservation of sources with no parent, another parent, or no registry entry.

## v0.9.71 - 2026-11-23

### Changed

- Require checking a confirmation box before removing an appliance.
- Always expose selected power readings through a named HAM entity; leave external source associations untouched, release legacy direct HAM associations, and use the `(HAM Proxy)` label only when the source requires a proxy.

### Tests

- Verify unchecked removal confirmation leaves the appliance unchanged and checked confirmation removes it.
- Verify power naming, source preservation, proxy labeling, and cleanup of legacy direct associations.

## v0.9.70 - 2026-11-23

### Changed

- Reserve the `(HAM Proxy)` marker for entities duplicated to preserve an existing Home Assistant device association; name external-energy wrappers **Energy consumed** and preserve existing entity IDs.
- Use an explicit **Remove** action label in the localized appliance-removal confirmation.

### Tests

- Verify external-energy wrapper naming and preservation of existing entity IDs.
- Verify localized appliance-removal confirmation labels.

## v0.9.69 - 2026-11-21

### Fixed

- Migrate current-format version 1 and 13 config entries to version 14 without changing saved data or options, preventing Home Assistant from rejecting existing entries as newer than the integration.

### Tests

- Verify current-format version 1 and 13 config entries migrate successfully with data and options preserved.

## v0.9.68 - 2026-11-21

### Changed

- Add Marketplace categories for appliances and cleaning, climate, and media and entertainment.
- Document Home Assistant's global entity ID format, its defaults, and how to change or recreate IDs.
- Remove historical config-entry migration steps because no previous integration format needs to be supported yet; retain the migration hook for future format changes.

### Tests

- Verify that unsupported config-entry versions are rejected without modifying saved data.

## v0.9.67 - 2026-11-20

### Changed

- Follow Home Assistant's translated entity naming for proxies instead of deriving their visible names and entity IDs from source entities or fixed English capability slugs.
- Keep the `(HAM Proxy)` name marker and `_ham_proxy` default ID suffix while preserving existing registry IDs and user customizations.

### Tests

- Verify translated proxy names, default ID suffixes, source replacement stability, and preservation of existing IDs.

## v0.9.66 - 2026-11-20

### Changed

- Base visible HAM proxy entity IDs on the appliance and represented capability instead of the replaceable source entity.
- Migrate legacy source-based proxy IDs to the stable appliance-based IDs while preserving user-customized entity IDs.

### Tests

- Cover proxy entity IDs across all profiles and verify that replacing a power source preserves the proxy entity ID.

## v0.9.65 - 2026-11-11

### Changed

- Make the mailbox main-door contact optional in both mailbox profiles; retain manual pending-mail clearing when it is omitted.
- Allow an optional area to be assigned during initial device setup.

### Tests

- Cover mailbox setup without a main-door contact and area assignment during initial setup.

## v0.9.64 - 2026-11-11

### Changed

- Rename the energy total output to Energy consumed and power readings to Current Power, including their HAM Proxy labels.
- Keep energy and power proxy names consistent across appliances instead of inheriting the source entity name.

### Tests

- Verify translated labels and consistent source-backed proxy names across profiles.

## v0.9.63 - 2026-11-11

### Fixed

- Defer unavailable-input Repairs issues until Home Assistant has completed startup, avoiding transient warnings while source integrations are loading.
- Deduplicate Repairs issues when multiple appliances share the same unavailable input and remove legacy per-appliance issues.

### Tests

- Cover shared inputs, startup availability reconciliation, and issue cleanup after recovery.

## v0.9.62 - 2026-11-10

### Fixed

- Correct the lock-state binary sensor to follow Home Assistant's `lock` device-class semantics.
- Show locked, unlocked, and unknown padlock icons for the lock-state sensor.

### Tests

- Verify lock-state values and icons for locked, unlocked, transitional, and unavailable states.

## v0.9.61 - 2026-11-10

### Added

- Expose a lock-state binary sensor for opening devices with a configured lock.
- Translate the lock-state sensor name in English, Catalan, and Spanish.

### Tests

- Cover lock-state transitions, unavailable states, and omission when no lock is configured.

## v0.9.60 - 2026-11-09

### Added

- Add sliding doors to the Openings group with translated activity state.
- Allow an optional area to be assigned when adding an appliance to an existing group.

### Tests

- Cover sliding-door setup and runtime behavior, and area assignment without changing existing device areas.

## v0.9.59 - 2026-11-09

### Added

- Add fan-entity activity detection and control proxies for fan entities.
- Add Small appliances profiles for generic switch-controlled devices and robot vacuums.
- Add native fan and vacuum proxies that preserve source ownership and forward supported controls.

### Fixed

- Align the config flow version with the latest migration version to prevent new entries from entering a migration error state.

### Tests

- Cover profile setup, activity-state handling, proxy controls, source associations, translations, and compatibility with the current Home Assistant version.

## v0.9.58 - 2026-11-08

### Added

- Add an Electronics group with screen, AV equipment, console, and computer profiles. Screens and AV equipment also support media-player activity detection.
- Preserve media-player source ownership and controls with native proxies when the source already belongs to another device.
- Add optional power and cumulative-energy readings to electronics profiles.

### Tests

- Cover electronics profile CRUD, media-player activity transitions, source association, proxy controls, translations, and documentation requirements.

## v0.9.57 - 2026-11-07

### Added

- Expose a persistent sensor for energy consumed during the most recently completed cycle. Use cumulative-energy deltas when configured, otherwise integrate power during confirmed activity.
- Translate the new sensor name in English, Catalan, and Spanish.

### Tests

- Cover power integration, external-meter precedence and failures, source changes, persistence, sensor metadata, and profile eligibility.

## v0.9.56 - 2026-11-06

### Fixed

- Sort appliance classes and activity modes in the add-appliance options flow using the active language.

### Tests

- Cover grouped air-conditioner climate transitions, direct source association, running state, and last-cycle duration.

## v0.9.55 - 2026-11-06

### Added

- Add climate-entity activity detection for air conditioners, preserving original controls.
- Add Fan to Climate control with power-sensor and smart-switch activity detection.
- Expose fan running state, last active duration, optional power/energy readings, and cycle start/end actions.

## v0.9.54 - 2026-11-06

### Changed

- Update installation instructions for the Home Assistant Marketplace and custom repository setup.

## v0.9.53 - 2026-11-06

### Fixed

- Register activity-mode steps for every appliance group in the options flow, preventing invalid flows when adding appliances.
- Use the consistent pending-to-unload state for mailbox arrivals instead of an occupancy state.

### Changed

- Clarify that the shared door-open alarm applies to refrigerators and freezers.

## v0.9.52 - 2026-11-06

### Added

- Add a persistent duration sensor for the last completed unlocked period when an optional lock is configured.

## v0.9.51 - 2026-11-06

### Added

- Expose the localized appliance class as `ham_source_class` in shared action templates.

## v0.9.50 - 2026-11-06

### Fixed

- Render Jinja templates in shared Home Assistant actions, including source-entity area references.

## v0.9.49 - 2026-11-06

### Tests

- Add component coverage for registering a mailbox device and its pending entity after adding it from group options.

## v0.9.48 - 2026-11-06

### Fixed

- Keep mailbox devices with legacy configurations lacking a main-door sensor visible, with occupancy status and a manual clear button.
- Require a separate main-door contact when adding a mailbox.

## v0.9.47 - 2026-11-06

### Fixed

- Refresh a category's devices and entities immediately after adding an appliance from its options.
- Keep source-derived proxy entity IDs stable without adding the managed appliance name as a prefix.

## v0.9.46 - 2026-11-06

### Added

- Require explicit confirmation before removing a device; cancellation leaves it unchanged.
- Add appliances from a group's options with the group preselected and a name field.

### Changed

- Alphabetize management actions and use translated appliance-class names when an existing device has no name.

## v0.9.45 - 2026-11-06

### Added

- Add appliances directly from each group's options.

### Changed

- Use plural Catalan labels for Openings and Deliveries.

## v0.9.44 - 2026-11-04

### Fixed

- Support Home Assistant 2026.10 entity and device registry naming, including unprefixed source names and legacy device cleanup.
- Use a translated Catalan illuminance proxy fallback when the source has no registered name.

## v0.9.43 - 2026-11-04

### Changed

- Apply consistent direct association and proxy duplication rules to visible source entities across appliance profiles.
- Name source-backed proxies with the `(HAM Proxy)` suffix and source-derived entity IDs, including translated fallback names.
- Always proxy external cumulative-energy sensors so reset baselines remain local and the original source is unchanged.

### Fixed

- Normalize legacy proxy entity IDs without overwriting existing entities or repeatedly prefixing canonical IDs.

## v0.9.42 - 2026-11-04

### Fixed

- Expose Aquarium total energy from power or an optional cumulative energy sensor, and show its reset button only when the total is available.

### Changed

- Use source names with the `(HAM Proxy)` suffix for source-backed proxy entities.
- Clarify last-opening duration labels in all supported languages.

## v0.9.41 - 2026-11-04

### Added

- Add Aquarium profiles with smart-plug or power activity detection and optional illuminance, water-temperature, pH, and water-level readings.

### Changed

- Combine laundry and refrigeration under Large appliances, and place Aquarium under Animal care.
- Merge legacy laundry and refrigeration entries while preserving and deduplicating group actions; run each shared action only for profiles that support its hook.
- Expose only configured optional sensor readings and preserve unknown source states.

## v0.9.40 - 2026-11-04

### Changed

- Associate unassigned climate, cover, and lock sources directly with their managed appliance, and release those associations on unload.
- Show native-domain proxies by default, label them with the `(HAM Proxy)` suffix, and reveal integration-hidden proxies during migration without overriding user-hidden choices.
- Clarify open-duration sensor labels and use a window-shutter icon for associated shutters.

## v0.9.39 - 2026-11-03

### Added

- Add an independent, persistent open-duration sensor for an associated shutter.
- Use class-specific duration names and state icons for openings, shutters, and awnings.

### Changed

- Clear optional entity selections directly in setup and edit forms without an extra removal option.

## v0.9.38 - 2026-11-03

### Changed

- Give opening-state entities class-qualified names and distinguish the associated shutter state in all supported languages.
- Allow removing a saved associated shutter while editing a door.

### Fixed

- Show the translated options-flow message when removing the final device in a group.

## v0.9.37 - 2026-11-03

### Changed

- Use a shared state label for Access and solar-protection covers, and distinguish pending mailbox occupancy from the mail-slot state.
- Clarify that opening duration measures time open, not motor runtime.

## v0.9.36 - 2026-11-03

### Added

- Add an Access opening class for garage, shop, warehouse, and similar entries, with contact or primary-cover detection and an optional lock.
- Migrate existing cover-detected doors to the Access class and document the distinction from conventional doors and windows.

## v0.9.35 - 2026-11-03

### Changed

- Reuse unassigned climate, cover, and lock source entities on the managed device; retain native proxies when a source already belongs to a device.
- Release direct source-device associations on unload when the source still points to the managed device.
- Document the source association and proxy behavior in the requirements and README.

## v0.9.34 - 2026-11-03

### Fixed

- Remove embedded documentation URLs from translated group-action help so Hassfest validation passes.

## v0.9.33 - 2026-11-03

### Added

- Add primary-cover detection for doors and optional lock and associated-shutter capabilities for contact-based openings.
- Add open/closed and locked/unlocked group-action hooks, dispatched only for configured appliance capabilities.

### Changed

- Offer the ordered union of supported hooks in group action settings, and remove Blind from new sun-protection choices while preserving legacy entries.
- Align opening selectors, translations, runtime behavior, and documentation with the shared Door/Window model.

## v0.9.32 - 2026-11-02

### Fixed

- Prevent malformed-argument translation errors by removing literal Jinja delimiters from translated help text.

## v0.9.31 - 2026-11-02

### Changed

- Add clearer device-name and device-area template variables while retaining the previous names as aliases.
- Explain the exact template syntax and clarify that the source entity ID refers to the original input entity.

## v0.9.30 - 2026-11-02

### Changed

- Sort appliance-group choices by their localized display names.
- Clarify group-action triggers, schedules, repeats, and template variables in the UI and documentation.
- Explain how the integration adds activity tracking, actions, reminders, and alarms to compatible household devices.

### Fixed

- Prevent malformed translation arguments in the group-actions form and translate the last-appliance-removal message.
- Use current Home Assistant device-registry APIs for device lookups and appliance detachment.

## v0.9.29 - 2026-11-02

### Added

- Configure shared actions per appliance group, limited to hooks common to every profile, with appliance name, area, and source entity available to templates.

### Changed

- Use current Home Assistant device registry APIs for lookups, migration, and device ownership while retaining compatibility with older supported versions.

## v0.9.28 - 2026-11-02

### Changed

- Use singular Catalan group names "Tancament" and "Lliurament" in selectors and device models.
- Clarify activity-detection mode labels across supported languages and document the group, class, and mode hierarchy.

## v0.9.27 - 2026-11-02

### Changed

- Use the Catalan group name "Tancaments" consistently in selectors and device models.

## v0.9.26 - 2026-11-02

### Changed

- Show legacy generic opening devices as unknown rather than as an opening.

## v0.9.25 - 2026-11-02

### Changed

- Show the appliance group, class, and detection method in every device model, localized to Home Assistant's configured language.
- Keep adding devices in the main setup flow; use the options flow only to edit or remove devices.

## v0.9.24 - 2026-11-02

### Added

- Show the appliance group, class, and detection method in the air-conditioner device model, localized to Home Assistant's configured language.

### Changed

- Add appliances from the main setup flow to an existing group instead of showing a duplicate-group error.
- Keep the group management menu focused on editing and removing existing appliances.
- Use consistent device terminology across the supported translations.

## v0.9.23 - 2026-11-02

### Added

- Organize appliances into six groups with distinct appliance classes, localized labels, and class-aware device metadata.
- Prevent creating more than one config entry for the same appliance group.

### Changed

- Share the laundry activity profile across washers, dryers, and dishwashers while retaining each appliance's class and editable name.
- Migrate existing entries to the group and class taxonomy while preserving appliance and entity identifiers, registry customizations, and runtime state.
- Remove a group entry automatically when its last appliance is deleted.

## v0.9.22 - 2026-11-02

### Changed

- Localize category entry titles using Home Assistant's configured language.

### Fixed

- Keep category grouping in the integration page without creating empty category or profile devices.
- Remove legacy category and profile parent devices and detach appliance devices during setup and migration.
- Transfer only appliance devices when consolidating legacy config entries.

## v0.9.21 - 2026-11-02

### Fixed

- Avoid transferring category parents belonging to unrelated appliances during legacy entry consolidation.
- Use the registered category parent's device ID for Home Assistant's `via_device_id` device info.

## v0.9.20 - 2026-11-02

### Fixed

- Consolidate duplicate category parent devices safely during migration and reparent their appliance devices.
- Use current Home Assistant device registry APIs and parent-device identifiers, retaining compatibility with older supported versions.

## v0.9.19 - 2026-11-02

### Changed

- Store appliances under one config entry per general category, with independent add, edit, and remove controls for each appliance.
- Consolidate existing per-appliance entries automatically while preserving appliance identifiers, entity registry entries, device assignments, and runtime storage.
- Register only the configured category parent and attach all its appliance devices beneath it.

## v0.9.18 - 2026-11-01

### Changed

- Group appliance devices under their general category instead of a separate parent for each profile.
- Place contact-based, power-based, and climate-based air conditioners under the shared Thermostat category, and migrate devices from legacy profile parents.

## v0.9.17 - 2026-11-01

### Changed

- Keep appliances grouped under their profile devices and register every profile group, including types without configured appliances, while the integration has at least one appliance entry.

## v0.9.16 - 2026-11-01

### Added

- Group appliance devices under shared profile devices in Home Assistant's device registry.

### Changed

- Give climate-based appliances a dedicated thermostat category, separate from air conditioners configured by power or contact sensors.

## v0.9.15 - 2026-11-01

### Changed

- Expose contact-based openings and sun protection as open/closed state instead of reporting them as running; retain contact-driven cycle tracking.
- Accept opening, door, and window binary-sensor classes in contact selectors.
- Derive proxy entity IDs from their wrapped source entities.

## v0.9.14 - 2026-11-01

### Changed

- Hide climate, cover, and lock proxies by default; migrate existing visible proxies once, while preserving proxies already hidden by the user.
- Limit configurable durations to 24 hours and use an hours-based duration selector without a separate day field.

### Fixed

- Clear optional sensor selections when an options form omits them.

## v0.9.13 - 2026-11-01

### Added

- Add contact-sensor and cover profiles for sun protection, plus an opening profile with an optional lock.
- Add native climate, cover, and lock proxies that preserve original entity ownership and forward standard domain actions.

### Changed

- Migrate climate profiles to proxy entities instead of assigning the original climate entity to the managed device.
- Update profile forms and translations for the new profiles and proxy entities.
- Use native duration controls for configurable times, support values over 24 hours, and continue storing durations in seconds.
- Remove the `HH:MM:SS` format hint from duration labels.

## v0.9.12 - 2026-11-01

### Changed

- Display configurable durations as `HH:MM:SS` while storing them in seconds.
- Clear optional sensor selections when they are removed while editing an appliance.

## v0.9.11 - 2026-11-01

### Changed

- Reset the integration's displayed energy total to zero without changing an external energy sensor; show later increases from the reset baseline.

### Removed

- Remove the obsolete generic HACS integration creation guide.

## v0.9.10 - 2026-10-31

### Changed

- Keep the local energy reset button available when an external energy sensor is selected; reset only the locally calculated total.
- Hide standalone input wrappers for air-conditioner louver and mailbox sensors while retaining the profile's derived outputs.

### Fixed

- Remove obsolete air-conditioner and mailbox input wrappers from the entity registry.

## v0.9.9 - 2026-10-31

### Changed

- Shorten the energy reset button label across all supported languages.

### Fixed

- Remove stale pending-unload and energy-reset buttons when their configuration no longer supports them.

## v0.9.8 - 2026-10-30

### Added

- Add a device button to reset locally calculated energy totals without changing external energy sensors.

## v0.9.7 - 2026-10-30

### Changed

- Display cycle duration and estimated remaining time as `HH:MM:SS`.
- Detect air-conditioner activity from its climate mode so idle periods do not suppress cycle actions.
- Skip empty parameter forms when no optional settings are available.

## v0.9.6 - 2026-10-30

### Added

- Add optional actions for when pending laundry or mailbox contents are removed.

### Changed

- Use contact-specific open/closed icons for air-conditioner, mailbox-slot, and main-door input wrappers.

## v0.9.5 - 2026-10-30

### Changed

- Use consistent cycle-start and cycle-end action labels across appliance profiles and translations.
- Treat mailbox activity as a cycle from detected mail arrival until collection, with separate start and finish actions; preserve existing arrival actions.
- Use state-specific icons for air-conditioner activity and contact-based louver state.

## v0.9.4 - 2026-10-30

### Changed

- Rename the air-conditioner louver-contact mode and inputs to contact/opening sensor in all translations and documentation.
- Remove the contact/opening sensor from power-managed air-conditioner configuration and migrate existing entries to drop the obsolete selection.
- Remove the auxiliary contact/opening sensor from climate-managed air conditioners and mark the required climate entity explicitly in every translation.
- Clarify the mailbox slot input as a contact/opening sensor in its mode, field, model, and requirements labels.
- Add configurable activity start/finish actions to both refrigerator profiles.
- Remove compressor-inactivity and plug-off alarms from refrigerator profiles; keep the door alarm.
- Restore refrigerator sensor and action descriptions in all translations and config forms.

## v0.9.3 - 2026-10-30

### Fixed

- Keep running and pending states separate from input wrappers, including the air conditioner louver contact.
- Update mailbox motion wrappers for every source transition and reflect unavailable or missing inputs across all profiles.
- Avoid presenting a stale power reading as current while its source is unavailable.

## v0.9.2 - 2026-10-29

### Changed

- Refresh the integration icon to represent connected household devices.

## v0.9.1 - 2026-10-29

### Changed

- Publish the Home Activity Manager name in HACS repository metadata.

## v0.9.0 - 2026-10-29

### Added

- Give each appliance profile and activity category its own configuration steps and translated labels.
- Wrap configured binary input entities on the appliance device while preserving the original climate entity exception.
- Mark optional profile fields explicitly and verify all profiles and locales in tests.

### Fixed

- Pass the config-entry ID to Home Assistant's device-registry identifier lookup.

## v0.8.0 - 2026-10-29

### Added

- Represent configured input entities on each appliance device, reusing an equivalent integration output to avoid duplicate entities; keep original climate entities directly associated with the appliance.

### Changed

- Keep appliance type and activity mode read-only when editing, and clarify activity-source and accumulated-energy labels in Catalan, English, and Spanish.
- Use consistent binary-sensor terminology in the interface and documentation.

### Fixed

- Use the current Home Assistant device-registry lookup API for climate association, with a compatibility fallback for older versions.

## v0.7.0 - 2026-10-29

### Added

- Separate general appliance type from the required activity-detection mode; both remain visible and immutable after setup.
- Allow compatible auxiliary contact, power, energy, and smart-plug inputs independently of the selected activity source.
- Support an existing energy sensor's accumulated total or persistent energy calculation from power.

### Changed

- Preserve cycle timing when replacing an activity source; unavailable sources do not cause false transitions, and auxiliary power or plug states do not override the selected source.
- Require a replacement when changing the configured climate activity entity, preserving its original Home Assistant entity and controls.
- Update setup, options, translations, and documentation for the category-and-mode configuration flow.

## v0.6.1 - 2026-10-28

### Fixed

- Exclude climate entities with a parent device from the air-conditioner climate selector.

## v0.6.0 - 2026-10-28

### Added

- Add an air-conditioner profile that uses an existing unparented `climate` entity for activity detection and associates the original entity with the appliance device without creating a wrapper.
- Preserve the climate entity's original integration and controls, and return it to no device when deselected, replaced, or when the appliance is removed.

### Changed

- Use appliance-specific icons for laundry door states.
- Document the climate-backed air-conditioner profile and remove its obsolete under-consideration proposal.

## v0.5.2 - 2026-10-28

### Fixed

- Keep the derived power sensor available before its first valid reading; it reports an unknown value until a reading is available.

### Documentation

- Record read-only `climate` input for air-conditioner cycle detection as an area under consideration.

## v0.5.1 - 2026-10-28

### Changed

- Add state-aware MDI icons for appliance activity, doors, mailbox flap, pending status, and smart plugs, plus specific icons for sensors and the clear-pending button.

## v0.5.0 - 2026-10-28

### Added

- Add an immediate smart-plug-off alarm to every compatible appliance profile, with independent actions, repeat interval, repeat count, persistence, and rearming when the plug turns on.
- Distinguish appliance profile variants in the Home Assistant device model and expose the mail-slot flap state as a separate entity.

### Changed

- Keep the last valid power reading available through temporary sensor outages, including a valid reading of 0 W.
- Keep the configured appliance type fixed and omit it from the options form after setup.

## v0.4.0 - 2026-10-28

### Added

- Report configured input entities that are missing or unavailable as Home Assistant Repairs issues, and clear the issues when inputs recover.
- Keep the appliance profile fixed after setup; create a new device to use a different profile.
- Validate that mailbox arrival and main-door detection use separate entities.

### Changed

- Serialize actions within each event group and run reminder and alarm actions outside the deadline callback.
- Prevent stale alarm and reminder actions from changing a later state, and avoid catch-up bursts after slow actions or runtime unload.
- Start repeat intervals after the previous action completes.

## v0.3.0 - 2026-10-27

### Added

- Add profile-owned sensor inputs with profile-specific labels, descriptions, entity domains, and device-class filters.
- Add a smart-switch refrigerator profile with switch-based activity detection and a separate door sensor.
- Allow an optional controllable smart plug on the power-based refrigerator profile without replacing power-based detection.

### Changed

- Distinguish the capabilities of power-based and smart-switch refrigerators: the switch profile has no power, energy, or compressor-inactivity entities or alarm.
- Normalize profile-specific form fields to the existing canonical configuration keys to preserve stored configuration compatibility.
- Expand CRUD and runtime coverage for profile-specific selectors and smart-switch refrigerator behavior.

## v0.2.0 - 2026-10-27

### Added

- Add profile-specific configuration and entities for washers, dishwashers, dryers, air conditioners, and refrigerators.
- Detect air-conditioner activity from either power readings or a louver contact, and add independent refrigerator door and compressor alarms.
- Add mailbox profiles using an interior motion sensor or mail-slot flap contact, with arrival actions, pending-to-unload state, reminders, and main-door clearing.
- Add four-step profile-aware setup and options flows, with English, Spanish, and Catalan translations.
- Persist cycle, reminder, and alarm state and verify profile creation, editing, and deletion with unit and Home Assistant component tests.

### Compatibility

- Component tests passed with Home Assistant 2026.10.4.

## v0.1.0 - 2026-10-27

First public release of Home Activity Manager.

### Added

- Detect washer, dishwasher, and dryer cycles from power sensor readings.
- Configure per-appliance start, finish, maximum-runtime, and pending-unload actions.
- Track lifetime energy, last-cycle duration, estimated remaining time, and running state.
- Optionally monitor a door and smart plug, with pending-unload reminders and a clear-state button.
- Restore cycle and reminder state across Home Assistant restarts.

### Compatibility

- Component tests passed with Home Assistant 2026.10.4.
