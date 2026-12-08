<template>
  <nav class="session-history" aria-label="Recent sessions">
    <section v-for="group in groups" :key="group.title" class="history-group">
      <h2>{{ group.title }}</h2>
      <button
        v-for="session in group.sessions"
        :key="session.title"
        class="session-item"
        :class="{ active: session.active }"
        type="button"
        :aria-current="session.active ? 'page' : undefined"
      >
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
          <path
            d="M4 5.5h12v8a2 2 0 0 1-2 2H8l-4 2v-12Z"
            stroke="currentColor"
            stroke-width="1.4"
            stroke-linejoin="round"
          />
          <path
            d="M7 9h6M7 12h4"
            stroke="currentColor"
            stroke-width="1.4"
            stroke-linecap="round"
          />
        </svg>
        <span>{{ session.title }}</span>
        <span v-if="session.active" class="active-indicator" aria-hidden="true"></span>
      </button>
    </section>
  </nav>
</template>

<script setup lang="ts">
const groups = [
  {
    title: 'Today',
    sessions: [
      { title: 'Getting started with Levera', active: true },
      { title: 'Understanding my first week', active: false },
    ],
  },
  {
    title: 'Yesterday',
    sessions: [
      { title: 'How do I request time off?', active: false },
      { title: 'Benefits and health coverage', active: false },
    ],
  },
  {
    title: 'Previous 7 days',
    sessions: [
      { title: 'Setting up my workspace', active: false },
      { title: 'Company policies overview', active: false },
    ],
  },
]
</script>

<style scoped>
.session-history {
  flex: 1;
  padding-top: 1.6rem;
  overflow: auto;
}

.history-group + .history-group {
  margin-top: 1.65rem;
}

.history-group h2 {
  margin: 0 0 0.55rem 0.55rem;
  color: #929bad;
  font-size: 0.64rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

.session-item {
  width: 100%;
  min-height: 37px;
  padding: 0 0.55rem;
  display: flex;
  align-items: center;
  gap: 0.55rem;
  overflow: hidden;
  color: #68748a;
  border: 0;
  border-radius: 7px;
  background: transparent;
  font: inherit;
  font-size: 0.73rem;
  text-align: left;
}

.session-item + .session-item {
  margin-top: 0.16rem;
}

.session-item svg {
  width: 16px;
  height: 16px;
  flex: 0 0 auto;
  color: #9aa3b5;
}

.session-item span:first-of-type {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.session-item.active {
  color: #4e40ad;
  background: #f1effd;
  font-weight: 600;
}

.session-item.active svg {
  color: #7364d4;
}

.active-indicator {
  width: 6px;
  height: 6px;
  margin-left: auto;
  flex: 0 0 auto;
  border-radius: 50%;
  background: #7664e5;
}
</style>
