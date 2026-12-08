<template>
  <KnowledgeAssistantModule
    :user="user"
    :restoring="restoring"
    :session-error="sessionError"
    @retry-session="emit('retry-session')"
    @logout="emit('logout')"
  />
</template>

<script setup lang="ts">
import type { UserProfile } from '@/services/auth'
import KnowledgeAssistantModule from '@/modules/KnowledgeAssistant/KnowledgeAssistantModule.vue'

defineProps<{
  user: UserProfile | null
  restoring: boolean
  sessionError: string
}>()

const emit = defineEmits<{
  logout: []
  'retry-session': []
}>()
</script>
