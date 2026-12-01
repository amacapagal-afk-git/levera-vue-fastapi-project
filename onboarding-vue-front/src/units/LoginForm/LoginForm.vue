<template>
  <section class="auth-panel" aria-live="polite">
    <div class="panel-heading">
      <span class="panel-icon" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none">
          <path
            d="M7.5 10V7.5a4.5 4.5 0 0 1 9 0V10m-11 0h13a1.5 1.5 0 0 1 1.5 1.5v8A1.5 1.5 0 0 1 18.5 21h-13A1.5 1.5 0 0 1 4 19.5v-8A1.5 1.5 0 0 1 5.5 10Z"
            stroke="currentColor"
            stroke-width="1.7"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
          <circle cx="12" cy="15.5" r="1.2" fill="currentColor" />
        </svg>
      </span>
      <p class="panel-eyebrow">ACCOUNT ACCESS</p>
      <h2>Welcome back</h2>
      <p class="panel-description">Sign in with your onboarding account.</p>
    </div>

    <form @submit.prevent="submitLogin">
      <div class="field">
        <label for="username">Username</label>
        <input
          id="username"
          v-model.trim="form.username"
          autocomplete="username"
          placeholder="Your username"
          required
        />
      </div>

      <div class="field">
        <label for="password">Password</label>
        <input
          id="password"
          v-model="form.password"
          type="password"
          autocomplete="current-password"
          placeholder="Enter your password"
          required
        />
      </div>

      <button class="primary-button" type="submit" :disabled="loading">
        <span>{{ loading ? 'Signing in...' : 'Sign in' }}</span>
        <svg v-if="!loading" viewBox="0 0 20 20" fill="none" aria-hidden="true">
          <path
            d="M4 10h12m-5-5 5 5-5 5"
            stroke="currentColor"
            stroke-width="1.7"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
        <span v-else class="spinner" aria-hidden="true"></span>
      </button>
    </form>

    <p v-if="errorMessage" class="error" role="alert">{{ errorMessage }}</p>

    <div class="form-note">
      <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
        <path
          d="M10 2.5 4 5v4.2c0 3.8 2.6 6.7 6 8.3 3.4-1.6 6-4.5 6-8.3V5l-6-2.5Z"
          stroke="currentColor"
          stroke-width="1.4"
          stroke-linejoin="round"
        />
        <path
          d="m7.5 9.8 1.7 1.7 3.5-3.7"
          stroke="currentColor"
          stroke-width="1.4"
          stroke-linecap="round"
          stroke-linejoin="round"
        />
      </svg>
      Your session is protected with secure sign-in.
    </div>
  </section>
</template>

<script setup lang="ts">
import { reactive } from 'vue'

defineProps<{
  loading: boolean
  errorMessage: string
}>()

const emit = defineEmits<{
  submit: [credentials: { username: string; password: string }]
}>()

const form = reactive({
  username: '',
  password: '',
})

function submitLogin() {
  emit('submit', { username: form.username, password: form.password })
}
</script>

<style scoped>
.auth-panel {
  display: grid;
  gap: 1.65rem;
}

.panel-heading {
  display: grid;
  justify-items: start;
  gap: 0.35rem;
}

.panel-icon {
  width: 46px;
  height: 46px;
  margin-bottom: 0.7rem;
  display: grid;
  place-items: center;
  color: #6754dc;
  border: 1px solid #e8e4ff;
  border-radius: 14px;
  background: #f5f3ff;
}

.panel-icon svg {
  width: 24px;
  height: 24px;
}

.panel-eyebrow {
  color: #7564d8;
  font-size: 0.66rem;
  font-weight: 750;
  letter-spacing: 0.15em;
}

h2 {
  color: #17233c;
  font-size: 1.65rem;
  font-weight: 680;
  letter-spacing: -0.055em;
  line-height: 1.25;
}

.panel-description {
  color: #7a849a;
  font-size: 0.88rem;
  line-height: 1.6;
}

form {
  display: grid;
  gap: 1.15rem;
}

.field {
  display: grid;
  gap: 0.48rem;
}

label {
  color: #35415a;
  font-size: 0.79rem;
  font-weight: 650;
}

input {
  width: 100%;
  min-height: 48px;
  padding: 0 0.85rem;
  color: #1d2942;
  border: 1px solid #e3e7f0;
  border-radius: 10px;
  outline: none;
  background: #fbfcfe;
  font: inherit;
  font-size: 0.86rem;
  transition:
    border-color 150ms ease,
    box-shadow 150ms ease,
    background-color 150ms ease;
}

input::placeholder {
  color: #a4adbf;
}

input:hover {
  border-color: #cfd4e3;
}

input:focus {
  border-color: #8575e8;
  background: white;
  box-shadow: 0 0 0 3px rgba(103, 84, 220, 0.12);
}

button {
  min-height: 48px;
  border: 0;
  border-radius: 10px;
  font: inherit;
  font-size: 0.87rem;
  font-weight: 650;
  cursor: pointer;
  transition:
    background-color 150ms ease,
    box-shadow 150ms ease,
    transform 150ms ease;
}

.primary-button {
  width: 100%;
  padding: 0 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.6rem;
  color: white;
  background: linear-gradient(110deg, #705ee7, #5b49cf);
  box-shadow: 0 8px 18px rgba(93, 73, 207, 0.19);
}

.primary-button:hover:not(:disabled) {
  background: linear-gradient(110deg, #6552dc, #4f3cbd);
  box-shadow: 0 10px 22px rgba(93, 73, 207, 0.25);
  transform: translateY(-1px);
}

.primary-button svg {
  width: 18px;
  height: 18px;
}

button:disabled {
  cursor: wait;
  opacity: 0.75;
}

.form-note {
  padding-top: 1.15rem;
  display: flex;
  align-items: center;
  gap: 0.55rem;
  border-top: 1px solid #edf0f5;
  color: #8690a4;
  font-size: 0.72rem;
  line-height: 1.5;
}

.form-note svg {
  width: 18px;
  height: 18px;
  flex: 0 0 auto;
  color: #8575e8;
}

.error {
  margin-top: -0.5rem;
  padding: 0.7rem 0.8rem;
  color: #a52e27;
  border: 1px solid #f3d9d6;
  border-radius: 9px;
  background: #fff8f7;
  font-size: 0.78rem;
}

.spinner {
  width: 16px;
  height: 16px;
  border: 2px solid rgba(255, 255, 255, 0.45);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 700ms linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
</style>
