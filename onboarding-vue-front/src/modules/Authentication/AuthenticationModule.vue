<template>
  <DashboardPage
    v-if="user || restoringWorkspace"
    :user="user"
    :restoring="!sessionReady"
    :session-error="sessionError"
    @retry-session="restoreSession"
    @logout="signOut"
  />
  <LoginPage
    v-else
    :loading="loading"
    :error-message="errorMessage"
    :session-ready="sessionReady"
    @submit="submitLogin"
  />
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ApiError, getCurrentUser, login, logout, type UserProfile } from '@/services/auth'
import DashboardPage from '@/pages/DashboardPage.vue'
import LoginPage from '@/pages/LoginPage.vue'

const user = ref<UserProfile | null>(null)
const loading = ref(false)
const errorMessage = ref('')
const sessionError = ref('')
const sessionReady = ref(false)
const workspaceSessionKey = 'levera:workspace-open'
const restoringWorkspace = ref(
  sessionStorage.getItem(workspaceSessionKey) === 'true',
)

onMounted(restoreSession)

async function restoreSession() {
  loading.value = true
  sessionReady.value = false
  sessionError.value = ''
  try {
    user.value = await getCurrentUser()
    restoringWorkspace.value = true
    sessionStorage.setItem(workspaceSessionKey, 'true')
  } catch (error) {
    if (error instanceof ApiError && error.status === 401) {
      user.value = null
      restoringWorkspace.value = false
      sessionStorage.removeItem(workspaceSessionKey)
    } else if (restoringWorkspace.value) {
      sessionError.value = getErrorMessage(error)
    } else {
      errorMessage.value = getErrorMessage(error)
    }
  } finally {
    loading.value = false
    sessionReady.value = true
  }
}

async function submitLogin(credentials: { username: string; password: string }) {
  loading.value = true
  errorMessage.value = ''

  try {
    await login(credentials.username, credentials.password)
    user.value = await getCurrentUser()
    restoringWorkspace.value = true
    sessionStorage.setItem(workspaceSessionKey, 'true')
  } catch (error) {
    errorMessage.value = getErrorMessage(error)
  } finally {
    loading.value = false
  }
}

async function signOut() {
  loading.value = true
  errorMessage.value = ''

  try {
    await logout()
  } catch (error) {
    errorMessage.value = getErrorMessage(error)
  } finally {
    user.value = null
    restoringWorkspace.value = false
    sessionStorage.removeItem(workspaceSessionKey)
    loading.value = false
  }
}

function getErrorMessage(error: unknown): string {
  return error instanceof Error ? error.message : 'Something went wrong.'
}
</script>
