<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { db, type Campaign, type Character } from '@/db'
import { useRoute, useRouter } from 'vue-router'

//----------------------- CAMPAIGN RELATED -----------------------

const route = useRoute()
const id = Number(route.params.id)
const campaign = ref<Campaign>()
const router = useRouter()

const isEditing = ref(false)
const name = ref('')
const startDate = ref('')

const loadCampaign = async () => {
  campaign.value = await db.campaigns.get(id)
}

const deleteCampaign = async () => {
  if (!confirm('Delete this campaign? This action cannot be undone.')) return

  await db.campaigns.delete(id)
  router.push('/')
}

const startEditing = () => {
  if (!campaign.value) return

  name.value = campaign.value.name
  startDate.value = campaign.value.startDate
  isEditing.value = true
}

const updateCampaign = async () => {
  await db.campaigns.update(id, {
    name: name.value,
    startDate: startDate.value,
  })

  await loadCampaign()
  isEditing.value = false
}

onMounted(loadCampaign)

//----------------------- PLAYER RELATED -----------------------

const playerName = ref('')
const characterName = ref('')

const addPlayer = async () => {
  const playerId = await db.players.add({ name: playerName.value })
  await db.characters.add({ name: characterName.value, playerId, campaignId: id, isDead: false })

  playerName.value = ''
  characterName.value = ''

  await loadCharacters()
}

const characters = ref<Character[]>([])

const loadCharacters = async () => {
  characters.value = await db.characters.where('campaignId').equals(id).toArray()
}

onMounted(loadCharacters)
</script>

<template>
  <div v-if="campaign">
    <form v-if="isEditing" @submit.prevent="updateCampaign">
      <label
        >Name
        <input required v-model="name" />
      </label>

      <label
        >Start date
        <input required type="date" v-model="startDate" />
      </label>

      <button>Save</button>
      <button type="button" @click="isEditing = false">Cancel</button>
    </form>
    <div v-else>
      <h1>{{ campaign.name }}</h1>
      <p>{{ campaign.startDate }}</p>

      <button @click="startEditing">Edit</button>
      <button @click="deleteCampaign">Delete</button>

      <form @submit.prevent="addPlayer">
        <label
          >Player
          <input required v-model="playerName" />
        </label>

        <label
          >Character
          <input required v-model="characterName" />
        </label>

        <button>+ Add player</button>
      </form>

      <ul>
        <li v-for="character in characters" :key="character.id">{{ character.name }}</li>
      </ul>

      <RouterLink to="/">Return</RouterLink>
    </div>
  </div>
</template>
