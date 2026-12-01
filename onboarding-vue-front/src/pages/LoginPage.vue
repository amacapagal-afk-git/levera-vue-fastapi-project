<template>
  <main class="auth-page">
    <header class="topbar">
      <a class="brand" href="/" aria-label="Levera home">
        <span class="brand-mark" aria-hidden="true">
          <svg viewBox="0 0 32 32" fill="none">
            <path d="M8 7.5h6v11.2c0 2.2 1.2 3.4 3.4 3.4H24v5.1h-7.5C11.1 27.2 8 24 8 18.7V7.5Z" fill="currentColor" />
            <path d="M18 7.5h6v6h-6z" fill="currentColor" opacity=".58" />
          </svg>
        </span>
        <span class="brand-name">levera</span>
      </a>

      <div class="security-note">
        <span class="security-dot" aria-hidden="true"></span>
        Secure workspace access
      </div>
    </header>

    <div class="content">
      <section class="intro" aria-labelledby="page-title">
        <p class="eyebrow">YOUR ONBOARDING, IN ONE PLACE</p>
        <h1 id="page-title">
          Smart answers,
          <span>better work.</span>
        </h1>
        <p class="intro-copy">
          Sign in to continue your onboarding journey and keep everything moving
          forward.
        </p>

        <div class="benefit-list" aria-label="Workspace features">
          <div class="benefit">
            <span class="benefit-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none">
                <path d="m5 12.5 4.2 4.2L19 7" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </span>
            <span>Pick up where you left off</span>
          </div>
          <div class="benefit">
            <span class="benefit-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24" fill="none">
                <rect x="5" y="10" width="14" height="10" rx="2" stroke="currentColor" stroke-width="1.8" />
                <path d="M8 10V7a4 4 0 0 1 8 0v3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" />
              </svg>
            </span>
            <span>Your account stays protected</span>
          </div>
        </div>
      </section>

      <section
        v-if="!sessionReady"
        class="form-card session-card"
        aria-live="polite"
        aria-label="Restoring session"
      >
        <span class="session-spinner" aria-hidden="true"></span>
        <h2>Restoring your session</h2>
        <p>Checking your secure sign-in...</p>
      </section>

      <section v-else class="form-card" aria-label="Account sign in">
        <LoginForm
          :loading="loading"
          :error-message="errorMessage"
          @submit="emit('submit', $event)"
        />
      </section>
    </div>

    <footer class="page-footer">
      <span>LEVERA ONBOARDING</span>
      <span>Simple, secure, and ready when you are.</span>
    </footer>
  </main>
</template>

<script setup lang="ts">
import LoginForm from '@/units/LoginForm/LoginForm.vue'

defineProps<{
  loading: boolean
  errorMessage: string
  sessionReady: boolean
}>()

const emit = defineEmits<{
  submit: [credentials: { username: string; password: string }]
}>()
</script>

<style scoped>
.auth-page {
  --ink: #17233c;
  --muted: #758099;
  --line: #e8ebf3;
  --accent: #6754dc;
  --accent-dark: #5542c5;
  min-height: 100vh;
  padding: 0 clamp(1.25rem, 6vw, 6.5rem);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  color: var(--ink);
  background:
    radial-gradient(ellipse at 18% 82%, rgba(116, 100, 235, 0.1), transparent 34rem),
    radial-gradient(ellipse at 80% 8%, rgba(176, 190, 255, 0.18), transparent 28rem),
    #f7f8fc;
}

.topbar {
  width: min(100%, 1180px);
  min-height: 92px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 0.58rem;
  color: var(--ink);
  text-decoration: none;
}

.brand-mark {
  width: 36px;
  height: 36px;
  display: grid;
  place-items: center;
  color: white;
  border-radius: 12px;
  background: linear-gradient(145deg, #8272f2, #5542c5);
  box-shadow: 0 5px 12px rgba(86, 66, 197, 0.2);
}

.brand-mark svg {
  width: 27px;
  height: 27px;
}

.brand-name {
  font-size: 1.28rem;
  font-weight: 750;
  letter-spacing: -0.07em;
}

.security-note {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  color: #64708a;
  font-size: 0.82rem;
  font-weight: 550;
}

.security-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #48ad83;
  box-shadow: 0 0 0 4px rgba(72, 173, 131, 0.12);
}

.content {
  width: min(100%, 1050px);
  flex: 1;
  margin: 0 auto;
  padding: 2rem 0 4rem;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(360px, 430px);
  align-items: center;
  gap: clamp(3rem, 9vw, 9rem);
}

.intro {
  max-width: 520px;
  padding-bottom: 0.5rem;
}

.eyebrow {
  margin-bottom: 1.35rem;
  color: var(--accent);
  font-size: 0.72rem;
  font-weight: 750;
  letter-spacing: 0.16em;
}

h1 {
  max-width: 540px;
  font-size: clamp(2.8rem, 5vw, 4.5rem);
  font-weight: 680;
  letter-spacing: -0.075em;
  line-height: 1.04;
}

h1 span {
  display: block;
  color: var(--accent);
}

.intro-copy {
  max-width: 410px;
  margin-top: 1.4rem;
  color: #68748d;
  font-size: 1.04rem;
  line-height: 1.8;
}

.benefit-list {
  margin-top: 2.2rem;
  display: grid;
  gap: 0.9rem;
}

.benefit {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  color: #3d4962;
  font-size: 0.9rem;
  font-weight: 550;
}

.benefit-icon {
  width: 29px;
  height: 29px;
  display: grid;
  place-items: center;
  color: var(--accent);
  border: 1px solid #e6e2fc;
  border-radius: 9px;
  background: rgba(255, 255, 255, 0.78);
}

.benefit-icon svg {
  width: 17px;
  height: 17px;
}

.form-card {
  padding: clamp(1.7rem, 4vw, 2.55rem);
  border: 1px solid rgba(226, 230, 241, 0.9);
  border-radius: 24px;
  background: rgba(255, 255, 255, 0.92);
  box-shadow:
    0 24px 70px rgba(28, 38, 71, 0.09),
    0 3px 12px rgba(28, 38, 71, 0.035);
  backdrop-filter: blur(14px);
}

.session-card {
  min-height: 270px;
  display: grid;
  align-content: center;
  justify-items: center;
  gap: 0.75rem;
  text-align: center;
}

.session-spinner {
  width: 30px;
  height: 30px;
  margin-bottom: 0.4rem;
  border: 3px solid #e8e4ff;
  border-top-color: #6754dc;
  border-radius: 50%;
  animation: session-spin 750ms linear infinite;
}

.session-card h2 {
  color: #17233c;
  font-size: 1.15rem;
  font-weight: 650;
  letter-spacing: -0.035em;
}

.session-card p {
  color: #7a849a;
  font-size: 0.83rem;
}

@keyframes session-spin {
  to {
    transform: rotate(360deg);
  }
}

.page-footer {
  width: min(100%, 1180px);
  min-height: 62px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-top: 1px solid rgba(222, 226, 238, 0.8);
  color: #8992a7;
  font-size: 0.76rem;
}

.page-footer span:first-child {
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.12em;
}

@media (max-width: 820px) {
  .content {
    grid-template-columns: minmax(0, 1fr) minmax(320px, 0.9fr);
    gap: 2rem;
  }

  h1 {
    font-size: clamp(2.5rem, 6vw, 3.6rem);
  }
}

@media (max-width: 680px) {
  .auth-page {
    padding: 0 1.25rem;
  }

  .topbar {
    min-height: 76px;
  }

  .security-note {
    font-size: 0.74rem;
  }

  .content {
    grid-template-columns: 1fr;
    gap: 2rem;
    padding: 2.5rem 0 3rem;
  }

  .intro {
    text-align: center;
    margin: 0 auto;
  }

  .eyebrow {
    margin-bottom: 1rem;
  }

  h1 {
    margin: 0 auto;
    font-size: clamp(2.8rem, 12vw, 3.7rem);
  }

  .intro-copy {
    margin: 1rem auto 0;
    font-size: 0.96rem;
  }

  .benefit-list {
    display: none;
  }

  .form-card {
    width: min(100%, 430px);
    margin: 0 auto;
    padding: 1.5rem;
    border-radius: 20px;
  }
}

@media (max-width: 390px) {
  .security-note {
    gap: 0.4rem;
    font-size: 0.68rem;
  }

  .brand-name {
    font-size: 1.15rem;
  }

  .page-footer span:last-child {
    max-width: 140px;
    text-align: right;
  }
}

@media (prefers-reduced-motion: reduce) {
  .session-spinner {
    animation: none;
  }
}
</style>
