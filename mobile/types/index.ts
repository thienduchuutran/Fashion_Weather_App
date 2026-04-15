export type WeatherCondition =
  | 'clear'
  | 'cloudy'
  | 'rainy'
  | 'snowy'
  | 'windy'
  | 'foggy'

export interface WeatherInfo {
  temperatureC: number
  feelsLikeC: number
  condition: WeatherCondition
  temperatureZone: string
}

export interface Outfit {
  id: string
  name: string
  description: string
  imageUrl: string
  styleTags: string[]
  weatherTags: string[]
  trendScore: number
}

export interface ScoreBreakdown {
  weatherScore: number
  trendScore: number
  finalScore: number
  weatherCondition: string
  temperatureZone: string
}

export interface DailyRecommendation {
  id: string
  outfit: Outfit
  weather: WeatherInfo
  scoreBreakdown: ScoreBreakdown
  recommendedDate: string
}

export type FeedbackType =
  | 'liked'
  | 'disliked'
  | 'saved'
  | 'wore_it'
  | 'skipped'
