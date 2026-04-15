export const STYLE_REGIONS = ['k-fashion'] as const

export type StyleRegion = (typeof STYLE_REGIONS)[number]

export const DEFAULT_STYLE_REGION: StyleRegion = 'k-fashion'
