import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

const user = {
  id: 1,
  first_name: 'Test',
  last_name: 'User',
  email: 'test@example.test',
  phone_number: '5551234567',
  username: 'test-user',
}

function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })
}

describe('auth client', () => {
  beforeEach(() => {
    vi.resetModules()
  })

  afterEach(() => {
    vi.unstubAllGlobals()
  })

  it('refreshes an expired access token and retries the profile request', async () => {
    const fetchMock = vi.fn<typeof fetch>()
    vi.stubGlobal('fetch', fetchMock)
    fetchMock
      .mockResolvedValueOnce(
        jsonResponse({
          access_token: 'initial-access',
          token_type: 'bearer',
          expires_in: 120,
        }),
      )
      .mockResolvedValueOnce(
        jsonResponse({ detail: 'Could not validate credentials' }, 401),
      )
      .mockResolvedValueOnce(
        jsonResponse({
          access_token: 'refreshed-access',
          token_type: 'bearer',
          expires_in: 120,
        }),
      )
      .mockResolvedValueOnce(jsonResponse(user))

    const { getCurrentUser, login } = await import('../auth')
    await login('test-user', 'password')
    await expect(getCurrentUser()).resolves.toEqual(user)

    expect(fetchMock).toHaveBeenCalledTimes(4)
    expect(fetchMock.mock.calls[2]?.[0]).toBe('http://localhost:8000/auth/refresh')
    expect(fetchMock.mock.calls[2]?.[1]).toMatchObject({
      method: 'POST',
      credentials: 'include',
    })
    expect(
      new Headers(fetchMock.mock.calls[1]?.[1]?.headers).get('Authorization'),
    ).toBe('Bearer initial-access')
    expect(
      new Headers(fetchMock.mock.calls[3]?.[1]?.headers).get('Authorization'),
    ).toBe('Bearer refreshed-access')
  })

  it('restores a session from the refresh cookie after a page reload', async () => {
    const fetchMock = vi.fn<typeof fetch>()
    vi.stubGlobal('fetch', fetchMock)
    fetchMock
      .mockResolvedValueOnce(
        jsonResponse({
          access_token: 'restored-access',
          token_type: 'bearer',
          expires_in: 120,
        }),
      )
      .mockResolvedValueOnce(jsonResponse(user))

    const { getCurrentUser } = await import('../auth')
    await expect(getCurrentUser()).resolves.toEqual(user)

    expect(fetchMock).toHaveBeenCalledTimes(2)
    expect(fetchMock.mock.calls[0]?.[0]).toBe('http://localhost:8000/auth/refresh')
    expect(
      new Headers(fetchMock.mock.calls[1]?.[1]?.headers).get('Authorization'),
    ).toBe('Bearer restored-access')
  })
})
