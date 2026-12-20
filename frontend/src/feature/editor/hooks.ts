"use client";
import { useEffect, useState } from 'react';

import { type MarkerSettings, DEFAULT_SETTINGS } from './markerCatalog';

export function useMarkerSetting() {
  const [markerSettings, setMarkerSettings] = useState<MarkerSettings | null>(DEFAULT_SETTINGS);
}