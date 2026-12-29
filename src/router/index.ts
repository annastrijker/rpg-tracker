import { createRouter, createWebHistory } from 'vue-router'
import CampaignsView from '@/views/CampaignsView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'campaigns',
      component: CampaignsView,
    },
  ],
})

export default router
