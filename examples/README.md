# Commercial workflow starters

Use the existing Magic Hour nodes for one bounded client task. These are editable **ComfyUI workflow JSON files**, not new nodes or a second integration.

| Workflow | Input | Result | Paid step |
| --- | --- | --- | --- |
| [No-cost preview](no-cost-preview.json) | Included original product card | Local image preview | None |
| [Product launch](product-launch.json) | Your product image | Five-second product hero, saved locally | Image to Video |
| [Voiceover update](voiceover-lip-sync.json) | Cleared presenter video and voiceover | Five-second lip-sync result | Lip Sync |
| [Campaign face swap](campaign-face-swap.json) | Cleared video and approved face image | Five-second face swap | Face Swap (Video) |
| [Video finish](video-finish.json) | Your product footage and a bounded edit | Five-second edited video | AI Video Editor |

![Workflow maps. Native host execution is pending.](overview.png)

## Open safely

1. Install the current **active** Registry package: `comfy node install magic-hour@0.1.0`. Newer flagged versions are under the existing publisher review. These examples were checked against both the active archive and current source node declarations.
2. Copy [product-card.png](inputs/product-card.png) into `ComfyUI/input/`. It is original diagnostic artwork released under this repository's Apache-2.0 license. It is an input, not an AI output or a customer result.
3. Drag `no-cost-preview.json` onto the ComfyUI canvas. Queue once. This graph has no Magic Hour node, needs no API key and does not make a paid API request.
4. Open a commercial graph. Its Magic Hour node is disabled (`mode: 2`, Never). Replace every input with media you own or have permission to process. Video/audio inputs are intentionally empty; the face-swap graph also requires your own approved face image.
5. Review [current API pricing](https://docs.magichour.ai/pricing), account credits and model availability before enabling a paid node. The examples do not estimate or cap charges. Check a supported short duration/resolution for the chosen model; `default` delegates model selection to the API. Right-click the paid node, choose **Mode → Always**, then Queue once only when ready to spend credits. Repeated requests can incur repeated charges.
6. The result is downloaded by the Magic Hour node to `ComfyUI/output/magic_hour/`. `SaveVideo` adds a native preview and local saved file under `ComfyUI/output/MagicHour/`. Preserve this local file if you need durable delivery. A signed API download URL is not a permanent public asset.

## Interrupted or failed jobs

The current nodes submit and wait in one execution. They do **not** expose a saved-project resume node, a preflight credit allowance, or a durable submission receipt. Do not assume re-queuing recovers the original job: it can buy another generation.

If execution stops, inspect the existing Magic Hour project/history and `output/magic_hour/` before deciding to retry. Preserve any project ID reported in the error. Stopping ComfyUI or a local wait does not cancel an accepted remote generation. Retrieve an existing completed result through the existing API/project history when available instead of starting another paid job. No automatic retry or unsupported recovery behavior is added by these examples.

## Output review

For product footage, inspect product shape, packaging, colors and lettering frame by frame. Keep logos, prices, claims and campaign typography in deterministic downstream layouts. Looping playback does not guarantee a visually seamless loop. For face swap and lip sync, use only consented likenesses/voices and inspect identity, alignment and pronunciation before commercial use.

## Validation and distribution

JSON structure, reciprocal links, native media types, required Magic Hour inputs, widget values and disabled paid nodes have automated checks. Existing mocked SDK tests run without credits. **Native ComfyUI import/execution and generated-output quality remain untested**; these files are reviewable starters, not a production-readiness claim. The existing native install/resource gate and Registry review remain owned by PX-574.

Publisher copy: “Five bounded Magic Hour workflow starters for product heroes, campaign voiceovers, face swap and video finishing. Includes a local no-cost preview. Paid nodes are disabled until you review credits and enable them.”

Use this repository as the canonical download. After native validation and authorized publication, suitable distribution routes include the existing [Comfy Registry package](https://registry.comfy.org/nodes/magic-hour), a linked first-party tutorial, and a workflow post on [Comfy Workflows](https://comfyworkflows.com/). No listing, post or Registry version is submitted by this change.
