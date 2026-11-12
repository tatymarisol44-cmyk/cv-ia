import type { CapabilitiesResponse, HealthResponse } from '../types/api';

const configuredBaseUrl = import.meta.env.VITE_API_BASE_URL?.trim();
const BASE_URL = configuredBaseUrl ? configuredBaseUrl.replace(/\/$/, '') : '';

async function getJson<T>(path: string, signal?: AbortSignal): Promise<T> {
  const response = await fetch(`${BASE_URL}${path}`, {
    method: 'GET',
    signal,
    headers: { Accept: 'application/json' },
  });
  if (!response.ok) {
    throw new Error(`Error HTTP ${response.status}`);
  }
  return (await response.json()) as T;
}

export const api = {
  health: (signal?: AbortSignal) => getJson<HealthResponse>('/health', signal),
  importCapabilities: (signal?: AbortSignal) =>
    getJson<CapabilitiesResponse>('/api/v1/meta/import-capabilities', signal),
};
