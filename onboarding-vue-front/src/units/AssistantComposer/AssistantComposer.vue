<template>
  <form class="question-composer" @submit.prevent>
    <label class="sr-only" for="question">Ask your knowledge assistant</label>
    <textarea
      id="question"
      :value="modelValue"
      rows="2"
      placeholder="Ask anything about your work..."
      :disabled="disabled"
      @input="emit('update:modelValue', ($event.target as HTMLTextAreaElement).value)"
    ></textarea>
    <div class="composer-footer">
      <span class="composer-hint">
        <svg viewBox="0 0 18 18" fill="none" aria-hidden="true">
          <path
            d="M9 2.5 10.4 7l4.6 1.5-4.6 1.6L9 14.5l-1.5-4.4L3 8.5 7.5 7 9 2.5Z"
            stroke="currentColor"
            stroke-width="1.2"
            stroke-linejoin="round"
          />
        </svg>
        Answers are based on your company knowledge
      </span>
      <button
        class="send-button"
        type="submit"
        :disabled="!modelValue.trim() || disabled"
        aria-label="Send question"
      >
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
          <path
            d="M10 15.5v-11m-4.5 4.5L10 4.5l4.5 4.5"
            stroke="currentColor"
            stroke-width="1.7"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
      </button>
    </div>
  </form>
</template>

<script setup lang="ts">
defineProps<{
  modelValue: string
  disabled: boolean
}>()

const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<style scoped>
.question-composer {
  width: 100%;
  margin-top: 1.15rem;
  padding: 0.9rem 0.9rem 0.65rem 1rem;
  border: 1px solid #e1e4ee;
  border-radius: 15px;
  background: rgba(255, 255, 255, 0.94);
  box-shadow:
    0 9px 28px rgba(30, 40, 72, 0.055),
    0 1px 3px rgba(30, 40, 72, 0.035);
  transition:
    border-color 150ms ease,
    box-shadow 150ms ease;
}

.question-composer:focus-within {
  border-color: #beb5f3;
  box-shadow:
    0 0 0 3px rgba(103, 84, 220, 0.08),
    0 9px 28px rgba(30, 40, 72, 0.06);
}

.question-composer textarea {
  width: 100%;
  min-height: 61px;
  resize: vertical;
  color: #35415a;
  border: 0;
  outline: 0;
  background: transparent;
  font: inherit;
  font-size: 0.84rem;
  line-height: 1.55;
}

.question-composer textarea::placeholder {
  color: #a2aabc;
}

.composer-footer {
  min-height: 34px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}

.composer-hint {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  color: #929bad;
  font-size: 0.63rem;
}

.composer-hint svg {
  width: 16px;
  height: 16px;
  color: #8170df;
}

.send-button {
  width: 32px;
  height: 32px;
  flex: 0 0 auto;
  display: grid;
  place-items: center;
  color: white;
  border: 0;
  border-radius: 9px;
  background: linear-gradient(145deg, #806fed, #5b49cf);
  box-shadow: 0 4px 9px rgba(93, 73, 207, 0.16);
}

.send-button:disabled {
  color: #a6adbb;
  background: #eceef4;
  box-shadow: none;
}

.send-button svg {
  width: 18px;
  height: 18px;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

@media (max-width: 420px) {
  .question-composer {
    padding: 0.8rem 0.7rem 0.6rem 0.8rem;
  }

  .composer-hint {
    font-size: 0.57rem;
  }
}
</style>
