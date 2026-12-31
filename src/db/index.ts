import { Dexie, type EntityTable } from 'dexie'

export interface Campaign {
  id: number
  name: string
  startDate: string
}

export interface Player {
  id: number
  name: string
}

export interface Character {
  id: number
  playerId: number
  campaignId: number
  name: string
  isDead: boolean
}

export const db = new Dexie('rpg-tracker') as Dexie & {
  campaigns: EntityTable<Campaign, 'id'>
  players: EntityTable<Player, 'id'>
  characters: EntityTable<Character, 'id'>
}

db.version(1).stores({ campaigns: '++id, name' })
db.version(2).stores({
  players: '++id, name',
  characters: '++id, playerId, campaignId, name',
})
