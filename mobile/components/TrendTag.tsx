import { Text, View, StyleSheet } from 'react-native'
import { colors, radius, spacing, typography } from '@/constants/theme'

export function TrendTag({ label }: { label: string }) {
  return (
    <View style={styles.tag}>
      <Text style={styles.text}>#{label}</Text>
    </View>
  )
}

const styles = StyleSheet.create({
  tag: {
    backgroundColor: colors.tagBg,
    paddingHorizontal: spacing.sm,
    paddingVertical: 4,
    borderRadius: radius.sm,
  },
  text: { ...typography.caption, color: colors.tagText },
})
