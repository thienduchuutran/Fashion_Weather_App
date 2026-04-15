import { useEffect, useState } from 'react'
import * as Location from 'expo-location'

type Coords = { latitude: number; longitude: number } | null

export function useWeather() {
  const [coords, setCoords] = useState<Coords>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let cancelled = false

    const load = async () => {
      const { status } = await Location.requestForegroundPermissionsAsync()
      if (status !== 'granted') {
        if (!cancelled) setError('Location permission denied')
        return
      }
      const pos = await Location.getCurrentPositionAsync({})
      if (cancelled) return
      setCoords({ latitude: pos.coords.latitude, longitude: pos.coords.longitude })
    }
    load()

    return () => {
      cancelled = true
    }
  }, [])

  return { coords, error }
}
