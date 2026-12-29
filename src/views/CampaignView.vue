<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { db, type Campaign } from '@/db'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const id = Number(route.params.id)
const campaign = ref<Campaign>()
const router = useRouter()

const loadCampaign = async () => {
  campaign.value = await db.campaigns.get(id)
}

const deleteCampaign = async () => {
  if (!confirm('Delete this campaign? This action cannot be undone.')) return

  await db.campaigns.delete(id)
  router.push('/')
}

onMounted(loadCampaign)
</script>

<template>
  <div v-if="campaign">
    <h1>{{ campaign.name }}</h1>
    <p>{{ campaign.startDate }}</p>
    <button @click="deleteCampaign">Delete</button>
    <RouterLink to="/">Return</RouterLink>
  </div>
</template>
