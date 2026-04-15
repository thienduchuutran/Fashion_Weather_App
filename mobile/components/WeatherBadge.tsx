import { Text, View, StyleSheet } from 'react-native'
import { colors, radius, spacing, typography } from '@/constants/theme'
import type { WeatherInfo } from '@/types'

const conditionLabel: Record<WeatherInfo['condition'], string> = {
  clear: 'Clear',
  cloudy: 'Cloudy',
  rainy: 'Rainy',
  snowy: 'Snow',
  windy: 'Windy',
  foggy: 'Foggy',
}

export function WeatherBadge({ weather }: { weather: WeatherInfo }) {
  return (
    <View style={styles.badge}>
      <Text style={styles.temp}>{Math.round(weather.temperatureC)}°C</Text>
      <Text style={styles.condition}>{conditionLabel[weather.condition]}</Text>
      <Text style={styles.feels}>
        Feels {Math.round(weather.feelsLikeC)}°
      </Text>
    </View>
  )
}

const styles = StyleSheet.create({
  badge: {
    flexDirection: 'row',
    alignItems: 'baseline',
    backgroundColor: colors.bgMuted,
    paddingHorizontal: spacing.md,
    paddingVertical: spacing.sm,
    borderRadius: radius.md,
    gap: spacing.sm,
  },
  temp: { ...typography.subtitle, color: colors.text },
  condition: { ...typography.body, color: colors.text },
  feels: { ...typography.caption, color: colors.textMuted },
})
