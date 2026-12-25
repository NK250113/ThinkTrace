import { HocuspocusProvider } from '@hocuspocus/provider';
import type * as Y from 'yjs';

type CreateProviderOptions = {
  document: Y.Doc;
  name: string;
};
export default function createProvider({document, name}: CreateProviderOptions) {
  return new HocuspocusProvider({
    url: process.env.NEXT_PUBLIC_HOCUSPOCUS_URL!,
    name,
    document,
  });
}