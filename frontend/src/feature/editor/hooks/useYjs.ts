import { useEffect, useState } from 'react'
import * as Y from 'yjs'
import { HocuspocusProvider } from '@hocuspocus/provider'

export default function useCollaboration(documentId: string) {
  const [ydoc] = useState(() => new Y.Doc())

  const [provider] = useState(
    () =>
      new HocuspocusProvider({
        url: 'ws://localhost:1234',
        name: documentId,
        document: ydoc,
      }),
  )

  useEffect(() => {
    return () => {
      provider.destroy()
      ydoc.destroy()
    }
  }, [provider, ydoc])

  return { ydoc, provider }
}