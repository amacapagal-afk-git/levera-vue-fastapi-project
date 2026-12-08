<template>
  <button
    v-if="open"
    class="sidebar-backdrop"
    type="button"
    aria-label="Close session history"
    @click="emit('close')"
  ></button>

  <aside class="sidebar" :class="{ 'sidebar-open': open }" aria-label="Workspace navigation">
    <a class="brand" href="/" aria-label="Levera home">
      <span class="brand-mark" aria-hidden="true">
        <svg viewBox="0 0 32 32" fill="none">
          <path
            d="M8 7.5h6v11.2c0 2.2 1.2 3.4 3.4 3.4H24v5.1h-7.5C11.1 27.2 8 24 8 18.7V7.5Z"
            fill="currentColor"
          />
          <path d="M18 7.5h6v6h-6z" fill="currentColor" opacity=".58" />
        </svg>
      </span>
      <span class="brand-name">levera</span>
      <span class="brand-label">KNOWLEDGE</span>
    </a>

    <button class="new-chat-button" type="button">
      <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
        <path d="M10 4v12M4 10h12" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" />
      </svg>
      New question
      <span class="shortcut">⌘ K</span>
    </button>

    <SearchBar placeholder="Search sessions" label="Search sessions" shortcut="⌘ F" />
    <SessionHistory />

    <div class="sidebar-bottom">
      <div class="help-card">
        <span class="help-icon" aria-hidden="true">?</span>
        <div>
          <strong>Need a hand?</strong>
          <span>Your assistant is here to help.</span>
        </div>
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
          <path
            d="m7.5 4 6 6-6 6"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
      </div>
      <div class="sidebar-user">
        <span class="user-avatar">{{ initials }}</span>
        <span class="user-copy">
          <strong>{{ user ? `${user.first_name} ${user.last_name}` : 'Restoring session' }}</strong>
          <small>{{ user ? 'Personal workspace' : 'Checking saved session' }}</small>
        </span>
        <button
          v-if="user"
          class="logout-icon"
          type="button"
          aria-label="Log out"
          title="Log out"
          @click="emit('logout')"
        >
          <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
            <path
              d="M8 4H5.5A1.5 1.5 0 0 0 4 5.5v9A1.5 1.5 0 0 0 5.5 16H8m4-9 3 3-3 3m3-3H8"
              stroke="currentColor"
              stroke-width="1.5"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </button>
      </div>
    </div>
  </aside>
</template>

<script setup lang="ts">
import type { UserProfile } from '@/services/auth'
import SearchBar from '@/components/SearchBar.vue'
import SessionHistory from '@/units/SessionHistory/SessionHistory.vue'

defineProps<{
  user: UserProfile | null
  initials: string
  open: boolean
}>()

const emit = defineEmits<{
  close: []
  logout: []
}>()
</script>

<style scoped>
.sidebar {
  z-index: 3;
  min-height: 100vh;
  padding: 1.4rem 1rem 0.9rem;
  display: flex;
  flex-direction: column;
  border-right: 1px solid #e8eaf1;
  background: rgba(255, 255, 255, 0.87);
}

.brand {
  min-height: 42px;
  padding: 0 0.35rem;
  display: flex;
  align-items: center;
  gap: 0.55rem;
  color: var(--ink);
  text-decoration: none;
}

.brand-mark {
  width: 32px;
  height: 32px;
  display: grid;
  place-items: center;
  color: white;
  border-radius: 11px;
  background: linear-gradient(145deg, #8272f2, #5542c5);
  box-shadow: 0 4px 10px rgba(86, 66, 197, 0.18);
}

.brand-mark svg {
  width: 25px;
  height: 25px;
}

.brand-name {
  font-size: 1.2rem;
  font-weight: 750;
  letter-spacing: -0.07em;
}

.brand-label {
  margin-left: auto;
  padding: 0.25rem 0.4rem;
  color: #7668c7;
  border: 1px solid #ebe8fa;
  border-radius: 6px;
  background: #f7f6fc;
  font-size: 0.55rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.new-chat-button {
  min-height: 42px;
  margin-top: 1.75rem;
  padding: 0 0.75rem;
  display: flex;
  align-items: center;
  gap: 0.55rem;
  color: white;
  border: 0;
  border-radius: 9px;
  background: linear-gradient(110deg, #705ee7, #5b49cf);
  box-shadow: 0 6px 14px rgba(93, 73, 207, 0.16);
  font: inherit;
  font-size: 0.8rem;
  font-weight: 600;
}

.new-chat-button svg {
  width: 18px;
  height: 18px;
}

.shortcut {
  margin-left: auto;
  color: rgba(255, 255, 255, 0.72);
  font-size: 0.65rem;
}

.sidebar-bottom {
  padding-top: 1rem;
  border-top: 1px solid #eff0f5;
}

.help-card {
  min-height: 59px;
  padding: 0.6rem;
  display: flex;
  align-items: center;
  gap: 0.6rem;
  border: 1px solid #eeeafc;
  border-radius: 10px;
  background: linear-gradient(110deg, #faf9ff, #fff);
}

.help-icon {
  width: 27px;
  height: 27px;
  flex: 0 0 auto;
  display: grid;
  place-items: center;
  color: #6b58d1;
  border-radius: 8px;
  background: #efedfc;
  font-size: 0.83rem;
  font-weight: 700;
}

.help-card div,
.user-copy {
  min-width: 0;
  display: grid;
  gap: 0.12rem;
}

.help-card strong,
.user-copy strong {
  overflow: hidden;
  color: #39445b;
  font-size: 0.69rem;
  font-weight: 650;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.help-card div span,
.user-copy small {
  overflow: hidden;
  color: #9099ab;
  font-size: 0.61rem;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.help-card > svg {
  width: 15px;
  height: 15px;
  margin-left: auto;
  flex: 0 0 auto;
  color: #929bad;
}

.sidebar-user {
  min-height: 58px;
  margin-top: 0.7rem;
  padding: 0 0.2rem;
  display: flex;
  align-items: center;
  gap: 0.6rem;
}

.user-avatar {
  width: 34px;
  height: 34px;
  flex: 0 0 auto;
  display: grid;
  place-items: center;
  color: #5b49cf;
  border: 1px solid #e8e4ff;
  border-radius: 11px;
  background: #f2efff;
  font-size: 0.72rem;
  font-weight: 700;
}

.user-copy {
  flex: 1;
}

.logout-icon {
  width: 31px;
  height: 31px;
  display: grid;
  place-items: center;
  color: #8992a5;
  border: 0;
  border-radius: 8px;
  background: transparent;
}

.logout-icon:hover {
  color: #b42318;
  background: #fff3f1;
}

.logout-icon svg {
  width: 17px;
  height: 17px;
}

.sidebar-backdrop {
  display: none;
}

@media (max-width: 980px) {
  .sidebar {
    padding-right: 0.8rem;
    padding-left: 0.8rem;
  }
}

@media (max-width: 700px) {
  .sidebar {
    position: fixed;
    inset: 0 auto 0 0;
    width: min(290px, calc(100vw - 48px));
    min-height: 100dvh;
    transform: translateX(-102%);
    transition: transform 180ms ease;
  }

  .sidebar.sidebar-open {
    transform: translateX(0);
  }

  .sidebar-backdrop {
    position: fixed;
    z-index: 2;
    inset: 0;
    display: block;
    border: 0;
    background: rgba(25, 32, 54, 0.24);
  }
}

@media (max-width: 420px) {
  .brand-label {
    font-size: 0.49rem;
  }
}
</style>
