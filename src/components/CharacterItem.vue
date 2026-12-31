<script setup lang="ts">
import { ref } from 'vue'
import { db, type Character } from '@/db'

const props = defineProps<{ character: Character }>()
const emit = defineEmits<{ changed: []; delete: [] }>()

const isEditing = ref(false)
const editedCharacterName = ref('')

const startEditingCharacter = () => {
  editedCharacterName.value = props.character.name
  isEditing.value = true
}

const updateCharacter = async () => {
  await db.characters.update(props.character.id, {
    name: editedCharacterName.value,
  })
  isEditing.value = false
  emit('changed')
}
</script>

<template>
  <form v-if="isEditing" @submit.prevent="updateCharacter">
    <label
      >Character name
      <input required v-model="editedCharacterName" />
    </label>
    <button>Save</button>
    <button type="button" @click="isEditing = false">Cancel</button>
    <button type="button" @click="emit('delete')">Delete</button>
  </form>
  <div v-else>
    <span>{{ character.name }}</span>
    <button @click="startEditingCharacter">Edit</button>
  </div>
</template>
