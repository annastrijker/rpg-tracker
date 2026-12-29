<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { db, type Campaign } from '@/db'
import { useRoute, useRouter } from 'vue-router'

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

      <RouterLink to="/">Return</RouterLink>
    </div>
  </div>
</template>
