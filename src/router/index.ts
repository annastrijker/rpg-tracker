import { createRouter, createWebHistory } from 'vue-router'
import CampaignsView from '@/views/CampaignsView.vue'
import CampaignView from '@/views/CampaignView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'campaigns',
      component: CampaignsView,
    },
    {
      path: '/campaigns/:id',
      name: 'campaign',
      component: CampaignView,
    },
  ],
})

export default router
