import React from "react";
import { Composition } from "remotion";
import { SergeantStubbyShort, SERGEANT_STUBBY_FRAMES } from "./videos/sergeant-stubby/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="SergeantStubbyShort" component={SergeantStubbyShort} durationInFrames={SERGEANT_STUBBY_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
