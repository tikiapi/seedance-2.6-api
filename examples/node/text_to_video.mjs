// Text to video: a prompt in, a video with sound out.

import { make } from "./tikiapi.mjs";

await make("text_to_video", {
  model: "seedance-2.6",
  prompt: "A golden retriever in a yellow raincoat steers a tiny wooden boat down a flooded city street at dusk. Slow tracking shot from the side, neon signs mirrored in the water, gentle rain, soft jazz from an open window",
  duration: 5,
  aspect_ratio: "16:9",
  resolution: "720p",
});
