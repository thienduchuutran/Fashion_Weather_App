import { ActivityIndicator, ScrollView, StyleSheet, Text, View } from 'react-native'
import { SafeAreaView } from 'react-native-safe-area-context'
import { useRouter } from 'expo-router'
import { OutfitCard } from '@/components/OutfitCard'
import { WeatherBadge } from '@/components/WeatherBadge'
import { useRecommendation } from '@/hooks/useRecommendation'
import { useWeather } from '@/hooks/useWeather'
import { colors, spacing, typography } from '@/constants/theme'

// TODO(phase1): real userId from device registration
const STUB_USER_ID = '00000000-0000-0000-0000-000000000000'

export default function TodayScreen() {
  const router = useRouter()
  const { coords, error: locationError } = useWeather()
  const rec = useRecommendation(
    coords?.latitude ?? null,
    coords?.longitude ?? null,
    STUB_USER_ID,
  )

  return (
    <SafeAreaView style={styles.safe} edges={['top']}>
      <ScrollView contentContainerStyle={styles.container}>
        <Text style={styles.heading}>Today's look</Text>

        {locationError ? (
          <Text style={styles.error}>{locationError}</Text>
        ) : null}

        {rec.status === 'loading' ? <ActivityIndicator /> : null}

        {rec.status === 'error' ? (
          <Text style={styles.error}>Couldn't load a recommendation: {rec.error}</Text>
        ) : null}

        {rec.status === 'success' ? (
          <View style={{ gap: spacing.md }}>
            <WeatherBadge weather={rec.data.weather} />
            <View
              style={{ gap: spacing.md }}
              onTouchEnd={() => router.push(`/outfit/${rec.data.outfit.id}`)}
            >
              <OutfitCard outfit={rec.data.outfit} />
            </View>
          </View>
        ) : null}
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.bg },
  container: { padding: spacing.lg, gap: spacing.lg },
  heading: { ...typography.title, color: colors.text },
  error: { ...typography.body, color: '#c0392b' },
})
