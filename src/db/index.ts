import { Dexie, type EntityTable } from 'dexie'

export interface Campaign {
  id: number
  name: string
  creationDate: Date
}

export const db = new Dexie('rpg-tracker') as Dexie & {
  campaigns: EntityTable<Campaign, 'id'>
}

db.version(1).stores({ campaigns: '++id,name' })
