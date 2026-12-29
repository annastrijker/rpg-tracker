<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { db, type Campaign } from '@/db'

const name = ref('')
const startDate = ref('')
const campaigns = ref<Campaign[]>([])

const addCampaign = async () => {
  await db.campaigns.add({
    name: name.value,
    startDate: startDate.value,
  })
  await loadCampaigns()
}

const loadCampaigns = async () => {
  campaigns.value = await db.campaigns.toArray()
}

onMounted(loadCampaigns)
</script>

<template>
  <h1>Campaigns</h1>
  <form @submit.prevent="addCampaign">
    <label
      >Name
      <input required v-model="name" />
    </label>

    <label
      >Start date
      <input required type="date" v-model="startDate" />
    </label>
    <button>+ Add</button>
  </form>
  <ul>
    <li v-for="campaign in campaigns" :key="campaign.id">
      <RouterLink :to="{ name: 'campaign', params: { id: campaign.id } }">{{
        campaign.name
      }}</RouterLink>
    </li>
  </ul>
</template>
