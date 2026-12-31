<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { db, type Character, type Player } from '@/db'
import CharacterItem from '@/components/CharacterItem.vue'

const props = defineProps<{ campaignId: number }>()

const playerName = ref('')
const characterName = ref('')
const isAdding = ref(false)

const selectedPlayer = ref<number | 'new'>('new')

const characters = ref<Character[]>([])
const players = ref<Player[]>([])

const addPlayer = async () => {
  let playerId: number

  if (selectedPlayer.value === 'new') {
    playerId = await db.players.add({ name: playerName.value })
  } else {
    playerId = selectedPlayer.value
  }

  await db.characters.add({
    name: characterName.value,
    playerId,
    campaignId: props.campaignId,
    isDead: false,
  })

  playerName.value = ''
  characterName.value = ''
  selectedPlayer.value = 'new'
  isAdding.value = false

  await loadCharacters()
  await loadPlayers()
}

const loadPlayers = async () => {
  players.value = await db.players.toArray()
}

onMounted(loadPlayers)

const loadCharacters = async () => {
  characters.value = await db.characters.where('campaignId').equals(props.campaignId).toArray()
}

onMounted(loadCharacters)

const deleteCharacter = async (character: Character) => {
  if (!confirm('Delete this character? This action cannot be undone.')) return

  await db.characters.delete(character.id)

  await deletePlayerIfUnused(character.playerId)

  await loadCharacters()
  await loadPlayers()
}

const deletePlayerIfUnused = async (playerId: number) => {
  const remaining = await db.characters.where('playerId').equals(playerId).count()
  if (remaining === 0) {
    await db.players.delete(playerId)
  }
}

const campaignPlayers = computed(() =>
  players.value.filter((player) =>
    characters.value.some((character) => character.playerId === player.id),
  ),
)

const getPlayerCharacters = (playerId: number) => {
  return characters.value.filter((character) => character.playerId === playerId)
}
</script>

<template>
  <section v-for="player in campaignPlayers" :key="player.id">
    <h2>{{ player.name }}</h2>
    <ul>
      <li v-for="character in getPlayerCharacters(player.id)" :key="character.id">
        <CharacterItem
          :character="character"
          @changed="loadCharacters"
          @delete="deleteCharacter(character)"
        />
      </li>
    </ul>
  </section>

  <form @submit.prevent="addPlayer" v-if="isAdding">
    <label
      >Player
      <select v-model="selectedPlayer">
        <option value="new">New player</option>
        <option v-for="player in players" :key="player.id" :value="player.id">
          {{ player.name }}
        </option>
      </select>
    </label>
    <label v-if="selectedPlayer === 'new'"
      >Player name
      <input required v-model="playerName" />
    </label>

    <label
      >Character name
      <input required v-model="characterName" />
    </label>

    <button>Save</button>
    <button type="button" @click="isAdding = false">Cancel</button>
  </form>

  <button v-else @click="isAdding = true">+ Add player</button>
</template>
