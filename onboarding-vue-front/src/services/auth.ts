const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'
).replace(/\/$/, '')

interface TokenResponse {
  access_token: string
  token_type: 'bearer'
  expires_in: number
}

export interface UserProfile {
  id: number
  first_name: string
  last_name: string
  email: string
  phone_number: string
  username: string
}

export class ApiError extends Error {
  constructor(
    public readonly status: number,
    message: string,
  ) {
    super(message)
    this.name = 'ApiError'
  }
}

let accessToken: string | null = null
let refreshRequest: Promise<string> | null = null

export async function login(username: string, password: string): Promise<void> {
  accessToken = null
  const response = await fetch(`${API_BASE_URL}/auth/token`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body: new URLSearchParams({ username, password }),
    credentials: 'include',
  })

  const tokens = await readResponse<TokenResponse>(response)
  accessToken = tokens.access_token
}

export async function getCurrentUser(): Promise<UserProfile> {
  if (!accessToken) {
    await refreshAccessToken()
  }

  let response = await requestCurrentUser()
  if (response.status === 401) {
    await refreshAccessToken()
    response = await requestCurrentUser()
  }

  return readResponse<UserProfile>(response)
}

export async function logout(): Promise<void> {
  try {
    const response = await fetch(`${API_BASE_URL}/auth/logout`, {
      method: 'POST',
      credentials: 'include',
    })
    await readResponse<{ message: string }>(response)
  } finally {
    accessToken = null
  }
}

async function requestCurrentUser(): Promise<Response> {
  if (!accessToken) {
    throw new Error('No access token is available')
  }

  return fetch(`${API_BASE_URL}/auth/me`, {
    headers: {
      Authorization: `Bearer ${accessToken}`,
    },
    credentials: 'include',
  })
}

function refreshAccessToken(): Promise<string> {
  if (!refreshRequest) {
    refreshRequest = performRefresh().finally(() => {
      refreshRequest = null
    })
  }

  return refreshRequest
}

async function performRefresh(): Promise<string> {
  const response = await fetch(`${API_BASE_URL}/auth/refresh`, {
    method: 'POST',
    credentials: 'include',
  })

  try {
    const tokens = await readResponse<TokenResponse>(response)
    accessToken = tokens.access_token
    return accessToken
  } catch (error) {
    accessToken = null
    throw error
  }
}

async function readResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const body = (await response.json()) as { detail?: unknown }
    const message =
      typeof body.detail === 'string'
        ? body.detail
        : `Request failed with status ${response.status}`
    throw new ApiError(response.status, message)
  }

  return (await response.json()) as T
}
