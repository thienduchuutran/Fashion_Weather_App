import { useEffect, useState } from 'react'
import { ActivityIndicator, ScrollView, StyleSheet, Text, View } from 'react-native'
import { useLocalSearchParams } from 'expo-router'
import { OutfitCard } from '@/components/OutfitCard'
import { api } from '@/services/api'
import { colors, spacing, typography } from '@/constants/theme'
import type { Outfit } from '@/types'

export default function OutfitDetailScreen() {
  const { id } = useLocalSearchParams<{ id: string }>()
  const [outfit, setOutfit] = useState<Outfit | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!id) return
    let cancelled = false
    api.outfits
      .getById(id)
      .then((res) => {
        if (!cancelled) setOutfit(res.data)
      })
      .catch((err: Error) => {
        if (!cancelled) setError(err.message)
      })
    return () => {
      cancelled = true
    }
  }, [id])

  if (error) {
    return (
      <View style={styles.center}>
        <Text style={styles.error}>{error}</Text>
      </View>
    )
  }

  if (!outfit) {
    return (
      <View style={styles.center}>
        <ActivityIndicator />
      </View>
    )
  }

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <OutfitCard outfit={outfit} />
    </ScrollView>
  )
}

const styles = StyleSheet.create({
  container: { padding: spacing.lg, gap: spacing.lg, backgroundColor: colors.bg },
  center: { flex: 1, alignItems: 'center', justifyContent: 'center' },
  error: { ...typography.body, color: '#c0392b' },
})
