import { Image, StyleSheet, Text, View } from 'react-native'
import { colors, radius, spacing, typography } from '@/constants/theme'
import { TrendTag } from './TrendTag'
import type { Outfit } from '@/types'

export function OutfitCard({ outfit }: { outfit: Outfit }) {
  return (
    <View style={styles.card}>
      <Image source={{ uri: outfit.imageUrl }} style={styles.image} />
      <View style={styles.body}>
        <Text style={styles.name}>{outfit.name}</Text>
        {outfit.description ? (
          <Text style={styles.description}>{outfit.description}</Text>
        ) : null}
        <View style={styles.tags}>
          {outfit.styleTags.slice(0, 4).map((tag) => (
            <TrendTag key={tag} label={tag} />
          ))}
        </View>
      </View>
    </View>
  )
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: colors.bg,
    borderRadius: radius.lg,
    borderWidth: 1,
    borderColor: colors.border,
    overflow: 'hidden',
  },
  image: {
    width: '100%',
    aspectRatio: 3 / 4,
    backgroundColor: colors.bgMuted,
  },
  body: {
    padding: spacing.md,
    gap: spacing.sm,
  },
  name: { ...typography.title, color: colors.text },
  description: { ...typography.body, color: colors.textMuted },
  tags: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: spacing.xs,
    marginTop: spacing.xs,
  },
})
