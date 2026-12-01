import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import DashboardPage from '../DashboardPage.vue'

describe('DashboardPage', () => {
  it('shows the assistant composer, example session history, and signed-in user', () => {
    const wrapper = mount(DashboardPage, {
      props: {
        user: {
          id: 1,
          first_name: 'Taylor',
          last_name: 'Morgan',
          email: 'taylor@example.test',
          phone_number: '5551234567',
          username: 'taylor',
        },
        restoring: false,
        sessionError: '',
      },
    })

    expect(wrapper.text()).toContain('Good morning, Taylor.')
    expect(wrapper.get('textarea#question')).toBeTruthy()
    expect(wrapper.get('nav[aria-label="Recent sessions"]').text()).toContain(
      'Getting started with Levera',
    )
    expect(wrapper.text()).toContain('How do I request time off?')
    expect(wrapper.text()).not.toContain('Check session')
  })

  it('accepts typed questions in the composer', async () => {
    const wrapper = mount(DashboardPage, {
      props: {
        user: {
          id: 1,
          first_name: 'Taylor',
          last_name: 'Morgan',
          email: 'taylor@example.test',
          phone_number: '5551234567',
          username: 'taylor',
        },
        restoring: false,
        sessionError: '',
      },
    })

    await wrapper.get('textarea').setValue('How do I request time off?')

    expect(wrapper.get('textarea').element).toHaveProperty(
      'value',
      'How do I request time off?',
    )
    expect(wrapper.get('button[aria-label="Send question"]').attributes('disabled')).toBeUndefined()
  })

  it('shows the dashboard shell without personal details while restoring a session', () => {
    const wrapper = mount(DashboardPage, {
      props: {
        user: null,
        restoring: true,
        sessionError: '',
      },
    })

    expect(wrapper.text()).toContain('Welcome back.')
    expect(wrapper.text()).toContain('Restoring session')
    expect(wrapper.get('textarea#question').attributes('disabled')).toBeDefined()
  })
})
