<script setup lang="ts">
import { ref } from 'vue'
import { db } from '@/db'

const name = ref('')
const startDate = ref('')

const addCampaign = async () => {
  await db.campaigns.add({
    name: name.value,
    startDate: startDate.value,
  })
}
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
</template>
