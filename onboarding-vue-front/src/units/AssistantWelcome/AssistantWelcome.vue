<template>
  <div class="assistant-welcome">
    <div class="welcome-block">
      <span class="assistant-mark" aria-hidden="true">
        <svg viewBox="0 0 32 32" fill="none">
          <path
            d="M16 3.5 18.9 12l8.6 3-8.6 2.9-2.9 8.6-2.9-8.6L4.5 15l8.6-3L16 3.5Z"
            fill="currentColor"
          />
          <path
            d="m25.5 20 .9 2.6 2.6.9-2.6.9-.9 2.6-.9-2.6-2.6-.9 2.6-.9.9-2.6Z"
            fill="currentColor"
            opacity=".58"
          />
        </svg>
      </span>
      <p class="welcome-eyebrow">YOUR KNOWLEDGE COMPANION</p>
      <h1>{{ firstName ? `Good morning, ${firstName}.` : 'Welcome back.' }}</h1>
      <p class="welcome-copy">
        What would you like to know? Ask a question and find the guidance you
        need to move forward.
      </p>
    </div>

    <div class="suggestions" aria-label="Suggested questions">
      <p>Not sure where to start?</p>
      <div class="suggestion-list">
        <button type="button">
          <span class="suggestion-icon violet" aria-hidden="true">
            <svg viewBox="0 0 20 20" fill="none">
              <path
                d="M5 3.5h7l3 3v10H5v-13Z"
                stroke="currentColor"
                stroke-width="1.4"
                stroke-linejoin="round"
              />
              <path
                d="M12 3.5v3h3M7.5 10h5M7.5 13h5"
                stroke="currentColor"
                stroke-width="1.4"
                stroke-linecap="round"
              />
            </svg>
          </span>
          Find a company policy
          <svg class="suggestion-arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path
              d="M3 8h10m-4-4 4 4-4 4"
              stroke="currentColor"
              stroke-width="1.3"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </button>
        <button type="button">
          <span class="suggestion-icon peach" aria-hidden="true">
            <svg viewBox="0 0 20 20" fill="none">
              <circle cx="10" cy="6" r="3" stroke="currentColor" stroke-width="1.4" />
              <path
                d="M4.5 16a5.5 5.5 0 0 1 11 0"
                stroke="currentColor"
                stroke-width="1.4"
                stroke-linecap="round"
              />
            </svg>
          </span>
          Get help with onboarding
          <svg class="suggestion-arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path
              d="M3 8h10m-4-4 4 4-4 4"
              stroke="currentColor"
              stroke-width="1.3"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </button>
        <button type="button">
          <span class="suggestion-icon mint" aria-hidden="true">
            <svg viewBox="0 0 20 20" fill="none">
              <rect x="3.5" y="5" width="13" height="11" rx="1.5" stroke="currentColor" stroke-width="1.4" />
              <path
                d="M7 5V3.5h6V5m-6 4h6m-6 3h4"
                stroke="currentColor"
                stroke-width="1.4"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
          </span>
          Learn about my benefits
          <svg class="suggestion-arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path
              d="M3 8h10m-4-4 4 4-4 4"
              stroke="currentColor"
              stroke-width="1.3"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  firstName: string | null
}>()
</script>

<style scoped>
.assistant-welcome {
  width: 100%;
}

.welcome-block {
  width: 100%;
  text-align: center;
}

.assistant-mark {
  width: 56px;
  height: 56px;
  margin: 0 auto 1.25rem;
  display: grid;
  place-items: center;
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.8);
  border-radius: 19px;
  background: linear-gradient(145deg, #8878f5, #5a47cc);
  box-shadow:
    0 11px 22px rgba(93, 73, 207, 0.2),
    inset 0 1px 0 rgba(255, 255, 255, 0.3);
}

.assistant-mark svg {
  width: 31px;
  height: 31px;
}

.welcome-eyebrow {
  color: #7665d5;
  font-size: 0.65rem;
  font-weight: 750;
  letter-spacing: 0.16em;
}

.welcome-block h1 {
  margin-top: 0.7rem;
  color: #202b44;
  font-size: clamp(2rem, 4vw, 2.8rem);
  font-weight: 680;
  letter-spacing: -0.065em;
  line-height: 1.15;
}

.welcome-copy {
  max-width: 500px;
  margin: 0.8rem auto 0;
  color: #7a849a;
  font-size: 0.91rem;
  line-height: 1.7;
}

.suggestions {
  width: 100%;
  margin-top: 3.3rem;
}

.suggestions > p {
  margin-bottom: 0.75rem;
  color: #8992a5;
  font-size: 0.69rem;
  font-weight: 550;
  text-align: center;
}

.suggestion-list {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.6rem;
}

.suggestion-list button {
  min-height: 82px;
  padding: 0.7rem;
  display: grid;
  grid-template-columns: 29px minmax(0, 1fr);
  align-content: center;
  align-items: center;
  gap: 0.45rem 0.55rem;
  color: #566178;
  border: 1px solid #e9ebf3;
  border-radius: 11px;
  background: rgba(255, 255, 255, 0.75);
  font: inherit;
  font-size: 0.68rem;
  font-weight: 550;
  line-height: 1.35;
  text-align: left;
}

.suggestion-list button:hover {
  border-color: #d7d1f6;
  background: white;
  box-shadow: 0 5px 16px rgba(34, 43, 74, 0.05);
}

.suggestion-icon {
  width: 28px;
  height: 28px;
  display: grid;
  place-items: center;
  border-radius: 9px;
}

.suggestion-icon svg {
  width: 17px;
  height: 17px;
}

.suggestion-icon.violet {
  color: #6754cf;
  background: #f0edff;
}

.suggestion-icon.peach {
  color: #c17855;
  background: #fff1e9;
}

.suggestion-icon.mint {
  color: #418d79;
  background: #eaf7f2;
}

.suggestion-arrow {
  width: 14px;
  height: 14px;
  grid-column: 2;
  color: #a6aebd;
}

@media (max-width: 980px) {
  .suggestion-list {
    grid-template-columns: 1fr;
  }

  .suggestion-list button {
    min-height: 54px;
    grid-template-columns: 29px minmax(0, 1fr) 16px;
  }

  .suggestion-arrow {
    grid-column: 3;
    grid-row: 1;
  }
}

@media (max-width: 700px) {
  .welcome-block h1 {
    font-size: clamp(1.8rem, 8vw, 2.4rem);
  }

  .welcome-copy {
    max-width: 420px;
    font-size: 0.84rem;
  }

  .suggestions {
    margin-top: 2.4rem;
  }
}

@media (max-width: 420px) {
  .suggestion-list button {
    min-height: 50px;
  }
}
</style>
