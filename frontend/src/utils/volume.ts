const volumeFormat = new Intl.NumberFormat('es-AR', {
  minimumFractionDigits: 4,
  maximumFractionDigits: 12,
});

export function formatVolume(value: number): string {
  return volumeFormat.format(value);
}
