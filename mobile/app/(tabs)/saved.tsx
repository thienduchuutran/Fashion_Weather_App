import { StyleSheet, Text, View } from 'react-native'
import { SafeAreaView } from 'react-native-safe-area-context'
import { colors, spacing, typography } from '@/constants/theme'

export default function SavedScreen() {
  return (
    <SafeAreaView style={styles.safe} edges={['top']}>
      <View style={styles.container}>
        <Text style={styles.heading}>Saved</Text>
        <Text style={styles.body}>
          Outfits you save will show up here. {/* TODO(phase1): list saved outfits */}
        </Text>
      </View>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  safe: { flex: 1, backgroundColor: colors.bg },
  container: { padding: spacing.lg, gap: spacing.md },
  heading: { ...typography.title, color: colors.text },
  body: { ...typography.body, color: colors.textMuted },
})
