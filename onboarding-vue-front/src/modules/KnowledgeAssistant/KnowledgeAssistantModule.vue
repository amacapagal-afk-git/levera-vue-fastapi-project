<template>
  <main class="workspace">
    <WorkspaceSidebar
      :user="user"
      :initials="initials"
      :open="sidebarOpen"
      @close="sidebarOpen = false"
      @logout="emit('logout')"
    />

    <section class="main-panel">
      <header class="workspace-header">
        <button
          class="mobile-menu"
          type="button"
          aria-label="Open session history"
          @click="sidebarOpen = true"
        >
          <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
            <path d="M3 5h14M3 10h14M3 15h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" />
          </svg>
        </button>
        <div class="breadcrumb">
          <span>Knowledge assistant</span>
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path d="m6 3.5 4.5 4.5L6 12.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          <strong>New question</strong>
        </div>
        <div class="header-actions">
          <span class="connection-status" :class="{ 'is-restoring': restoring }">
            <span aria-hidden="true"></span>
            {{ restoring ? 'Restoring session' : 'All systems ready' }}
          </span>
          <button
            v-if="user"
            class="header-avatar"
            type="button"
            :aria-label="`${user.first_name} ${user.last_name}`"
          >
            {{ initials }}
          </button>
          <span v-else class="header-avatar restoring-avatar" aria-label="Restoring account">
            ...
          </span>
        </div>
      </header>

      <div class="assistant-content">
        <div v-if="sessionError" class="session-error" role="alert">
          <span>{{ sessionError }}</span>
          <button type="button" @click="emit('retry-session')">Retry</button>
        </div>

        <AssistantWelcome :first-name="user?.first_name ?? null" />
        <AssistantComposer
          v-model="question"
          :disabled="restoring || Boolean(sessionError)"
        />

        <p class="disclaimer">
          AI can make mistakes. Check important information with your team.
        </p>
      </div>
    </section>
  </main>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import type { UserProfile } from '@/services/auth'
import AssistantComposer from '@/units/AssistantComposer/AssistantComposer.vue'
import AssistantWelcome from '@/units/AssistantWelcome/AssistantWelcome.vue'
import WorkspaceSidebar from '@/units/WorkspaceSidebar/WorkspaceSidebar.vue'

const props = defineProps<{
  user: UserProfile | null
  restoring: boolean
  sessionError: string
}>()

const emit = defineEmits<{
  logout: []
  'retry-session': []
}>()

const question = ref('')
const sidebarOpen = ref(false)
const initials = computed(
  () =>
    props.user
      ? `${props.user.first_name[0] ?? ''}${props.user.last_name[0] ?? ''}`.toUpperCase()
      : '...',
)
</script>

<style scoped>
.workspace {
  --ink: #17233c;
  --muted: #78839a;
  --line: #e9ebf2;
  --purple: #6754dc;
  min-height: 100vh;
  display: grid;
  grid-template-columns: 276px minmax(0, 1fr);
  color: var(--ink);
  background:
    radial-gradient(ellipse at 75% 4%, rgba(176, 190, 255, 0.14), transparent 30rem),
    #f8f9fc;
  font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.restoring-avatar {
  color: #8a94a8;
  border-color: #e8eaf1;
  background: #f7f8fb;
}

.main-panel {
  min-width: 0;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.workspace-header {
  min-height: 66px;
  padding: 0 clamp(1.3rem, 3.8vw, 3.4rem);
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(232, 234, 241, 0.8);
  background: rgba(255, 255, 255, 0.56);
}

.breadcrumb {
  display: flex;
  align-items: center;
  gap: 0.55rem;
  color: #8a94a8;
  font-size: 0.74rem;
}

.breadcrumb svg {
  width: 13px;
  height: 13px;
  color: #b2b9c7;
}

.breadcrumb strong {
  color: #38445c;
  font-weight: 600;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.connection-status {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  color: #818ba0;
  font-size: 0.68rem;
}

.connection-status span {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #49ad83;
  box-shadow: 0 0 0 3px rgba(73, 173, 131, 0.11);
}

.connection-status.is-restoring span {
  background: #d7a640;
  box-shadow: 0 0 0 3px rgba(215, 166, 64, 0.13);
}

.header-avatar {
  width: 32px;
  height: 32px;
  flex: 0 0 auto;
  display: grid;
  place-items: center;
  color: #5b49cf;
  border: 1px solid #e8e4ff;
  border-radius: 50%;
  background: #f2efff;
  font-size: 0.66rem;
  font-weight: 700;
}

.assistant-content {
  width: min(100% - 3rem, 720px);
  flex: 1;
  margin: 0 auto;
  padding: clamp(4rem, 12vh, 8rem) 0 2.4rem;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.session-error {
  width: 100%;
  margin-bottom: 1.4rem;
  padding: 0.75rem 0.9rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  color: #825a13;
  border: 1px solid #f0dfb8;
  border-radius: 10px;
  background: #fffaf0;
  font-size: 0.76rem;
}

.session-error button {
  flex: 0 0 auto;
  color: #5b49cf;
  border: 0;
  background: transparent;
  font: inherit;
  font-weight: 650;
  cursor: pointer;
}

.disclaimer {
  margin-top: 0.85rem;
  color: #9aa2b2;
  font-size: 0.63rem;
  text-align: center;
}

.mobile-menu {
  display: none;
}

@media (max-width: 980px) {
  .workspace {
    grid-template-columns: 246px minmax(0, 1fr);
  }

  .assistant-content {
    width: min(100% - 2.5rem, 720px);
  }

}

@media (max-width: 700px) {
  .workspace {
    display: block;
  }

  .main-panel {
    min-height: 100vh;
    min-height: 100dvh;
  }

  .workspace-header {
    min-height: 60px;
    padding: 0 1rem;
    gap: 0.75rem;
  }

  .mobile-menu {
    width: 32px;
    height: 32px;
    flex: 0 0 auto;
    display: grid;
    place-items: center;
    color: #606c84;
    border: 1px solid #e8eaf1;
    border-radius: 8px;
    background: white;
  }

  .mobile-menu svg {
    width: 18px;
    height: 18px;
  }

  .breadcrumb {
    flex: 1;
    gap: 0.35rem;
    overflow: hidden;
    font-size: 0.68rem;
    white-space: nowrap;
  }

  .breadcrumb span {
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .connection-status {
    display: none;
  }

  .assistant-content {
    width: min(100% - 2rem, 560px);
    padding: clamp(3rem, 9vh, 5rem) 0 1.7rem;
  }

}

@media (max-width: 420px) {
  .assistant-content {
    width: calc(100% - 1.5rem);
  }

}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    transition-duration: 0.01ms !important;
  }
}
</style>
