import { flushPromises, mount } from '@vue/test-utils'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { ApiError } from '@/services/auth'
import AuthenticationModule from '@/modules/Authentication/AuthenticationModule.vue'

const authMocks = vi.hoisted(() => ({
  getCurrentUser: vi.fn(),
  login: vi.fn(),
  logout: vi.fn(),
}))

vi.mock('@/services/auth', () => ({
  ApiError: class ApiError extends Error {
    constructor(
      public readonly status: number,
      message: string,
    ) {
      super(message)
    }
  },
  getCurrentUser: authMocks.getCurrentUser,
  login: authMocks.login,
  logout: authMocks.logout,
}))

const user = {
  id: 1,
  first_name: 'Taylor',
  last_name: 'Morgan',
  email: 'taylor@example.test',
  phone_number: '5551234567',
  username: 'taylor',
}

describe('AuthenticationModule session restoration', () => {
  beforeEach(() => {
    vi.clearAllMocks()
    sessionStorage.clear()
  })

  it('keeps the workspace visible while checking a remembered session', async () => {
    sessionStorage.setItem('levera:workspace-open', 'true')
    let restoreSession!: (profile: typeof user) => void
    authMocks.getCurrentUser.mockReturnValue(
      new Promise(resolve => {
        restoreSession = resolve
      }),
    )

    const wrapper = mount(AuthenticationModule)

    expect(wrapper.find('nav[aria-label="Recent sessions"]').exists()).toBe(true)
    expect(wrapper.text()).toContain('Restoring session')
    expect(wrapper.find('input#username').exists()).toBe(false)

    restoreSession(user)
    await flushPromises()

    expect(wrapper.text()).toContain('Good morning, Taylor.')
    expect(wrapper.find('input#username').exists()).toBe(false)
  })

  it('shows the login form only after confirming there is no restorable session', async () => {
    let rejectSession!: (error: Error) => void
    authMocks.getCurrentUser.mockReturnValue(
      new Promise((_, reject) => {
        rejectSession = reject
      }),
    )

    const wrapper = mount(AuthenticationModule)
    expect(wrapper.text()).toContain('Restoring your session')
    expect(wrapper.find('input#username').exists()).toBe(false)

    rejectSession(new ApiError(401, 'No active session'))
    await flushPromises()

    expect(wrapper.text()).not.toContain('Restoring your session')
    expect(wrapper.find('input#username').exists()).toBe(true)
    expect(wrapper.find('[role="alert"]').exists()).toBe(false)
  })

  it('clears the remembered workspace if its refresh session is rejected', async () => {
    sessionStorage.setItem('levera:workspace-open', 'true')
    authMocks.getCurrentUser.mockRejectedValue(new ApiError(401, 'No active session'))

    const wrapper = mount(AuthenticationModule)
    await flushPromises()

    expect(wrapper.find('nav[aria-label="Recent sessions"]').exists()).toBe(false)
    expect(wrapper.find('input#username').exists()).toBe(true)
    expect(sessionStorage.getItem('levera:workspace-open')).toBeNull()
  })
})
