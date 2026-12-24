import * as Y from 'yjs';
import { HocuspocusProvider } from '@hocuspocus/provider';

export const ydoc = new Y.Doc()

export const provider = new HocuspocusProvider({
  url: 'ws://localhost:1234',
  name: 'document-001',
  document: ydoc,
})

provider.on('connect', () => {
  console.log('Hocuspocus connected!')
})

provider.on('disconnect', () => {
  console.log('Hocuspocus disconnected!')
})

provider.on('synced', ({ state }: { state: boolean }) => {
  console.log('Hocuspocus synced:', state)
})

provider.on('status', ({ status }: { status: string}) => {
  console.log('Connection status:', status)
})