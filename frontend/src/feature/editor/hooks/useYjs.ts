import { useEffect, useState } from 'react';
import * as Y from 'yjs';
import { HocuspocusProvider } from '@hocuspocus/provider';

import createYDoc from '@/lib/yjs/ydoc';
import createProvider from '@/lib/hocuspocus/provider';

export default function useCollaboration(documentId: string) {
  const [ydoc] = useState(createYDoc());

  const [provider] = useState(createProvider({ document: ydoc, name: documentId }));
  useEffect(() => {
    return () => {
      provider.destroy()
      ydoc.destroy()
    }
  }, [provider, ydoc])

  return { ydoc, provider }
}