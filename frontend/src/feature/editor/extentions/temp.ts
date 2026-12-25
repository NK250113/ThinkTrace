"use client";

export default function getUserTemp() {
  const params = new URLSearchParams(window.location.search)
  const userId = params.get('user') ?? 'A'

  const users = {
    A: {
      name: 'User A',
      color: '#ff0000',
    },
    B: {
      name: 'User B',
      color: '#0000ff',
    },
  }

  return users[userId as keyof typeof users] ?? users.A
}