interface Props {
  readonly state: 'loading' | 'up' | 'down';
}

export function StatusIndicator({ state }: Props) {
  const labels = {
    loading: 'Comprobando API…',
    up: 'API conectada',
    down: 'API sin conexión',
  } as const;

  return (
    <span className={`status-indicator status-indicator--${state}`} role="status" aria-live="polite">
      <span className="status-indicator__dot" aria-hidden="true" />
      {labels[state]}
    </span>
  );
}
