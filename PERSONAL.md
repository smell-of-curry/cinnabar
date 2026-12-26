# Cinnabar Personal for Apple Silicon

This is an independent noncommercial fork of Cinnabar v0.4.1 for personal play. It targets Bedrock 1.26.70.3. It has no affiliation with Mojang or Microsoft. Use your own Minecraft license. Refer to [the upstream license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).

## Privacy changes

The account core rejects both presence flags. It never starts the Cinnabar player connection or optional Xbox title activity. Roster lookups, shared emotes and cosmetics, marketplace delivery, automatic mod and client updates, and Discord activity and joins are disabled. The Microsoft inbox keeps explicit read and delete commands. Promotional impression, click and dismissal reports are dropped. These choices are enforced in the program even when importing settings.

This is still an online game client. It can contact Microsoft, Xbox, Minecraft services, Mojang's asset source on GitHub, image hosts, and game servers. Players and servers can still see game activity. Multiplayer defaults off for new local worlds. Enabling it can advertise eligible worlds to Xbox friends and friends of friends. Check this preference on imported worlds. Server content and optional imported mods have their own risks. Keep imported code and untrusted resource packs out of this installation. Logs, crash dumps and owner-only account files are sensitive. Never upload the data folder.

## Personal builds

Use the Personal macOS workflow on this branch. It compiles the client, core, compiler and helpers from the locked source, then produces a short-lived CI artifact with an ad hoc signature. This is not Apple notarization. The first interactive launch requires the Minecraft EULA and asset preparation. Use a separate Microsoft sign-in. The default data folder is `~/Library/Application Support/Cinnabar Personal`. There is no migration from other launchers.

The stock release workflow and its secrets are not used. Upstream workflow files are kept outside the active directory. For maintenance, inspect changes from the next tag on a separate branch, including new network calls, build scripts and workflows. Preserve this branch's privacy changes. Verify the checks and app digest before installing. Avoid automatic sync or upstream binary updates.
