# Source policy for Ableton Extensions SDK work

The SDK is young, beta, and easy to confuse with older Ableton extension surfaces. Treat source grounding as part of the work, not paperwork.

## Authority order

1. **Official local SDK bundle**
   - Bundled docs, especially `docs/index.html` and API pages.
   - SDK packages/type declarations such as `@ableton-extensions/sdk` and `@ableton-extensions/cli`.
   - Official `ableton-create-extension` scaffold package if present.

2. **User's project**
   - `manifest.json`, `package.json`, `package-lock.json`, `tsconfig.json`, bundler config, and source files.
   - Installed `node_modules` and local `vendor/*.tgz`.

3. **Official public pages / videos**
   - Ableton Extensions page, SDK landing page, Ableton blog, and official YouTube tutorial.
   - These prove requirements and workflow, but not every API method.

4. **Public examples**
   - Example repos or `.ablx` projects, used as patterns with caveats.
   - Examples can be stale or unofficial; check SDK version and commit/date.

5. **Non-authority**
   - LOM/Python Remote Script docs, Max for Live docs, MCP tool schemas, Ableton Link SDK, generic JavaScript guesses, social posts, and marketing copy.

## API discipline

An API name is allowed only if one of these is true:

- It appears in local SDK docs/types.
- It appears in a verified public example and is labeled as example-derived.
- It is explicitly marked `PSEUDOCODE` or `UNVERIFIED`.

Never silently convert Python LOM or Max for Live concepts into Extensions SDK method names.

## When docs are unavailable

If the user has not provided the SDK bundle or an existing extension project:

- Use public facts to explain setup and shape.
- Provide a scaffold with placeholders.
- Ask for the SDK folder before doing API-heavy implementation.
- Do not claim exact API coverage beyond the observed beta snapshot in `api-index.md`.

## Public evidence currently used

- Official Extensions page: `https://www.ableton.com/en/live/extensions/`
- SDK landing page: `https://ableton.github.io/extensions-sdk/`
- Official blog: `https://www.ableton.com/en/blog/introducing-extensions-sdk/`
- Official tutorial video: `https://www.youtube.com/watch?v=LiXtOHsJZ6k`
- Official intro video: `https://www.youtube.com/watch?v=kzJFVI5CfzM`
- Public example repo: `https://github.com/federico-pepe/ableton-live-extensions`
- Public example repo: `https://github.com/bencodec/BBenCut`
- Public example repo: `https://github.com/olilarkin/paulstretch-for-live`
