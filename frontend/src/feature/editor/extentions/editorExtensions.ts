import Document from '@tiptap/extension-document';
import Paragraph from '@tiptap/extension-paragraph';
import Text from '@tiptap/extension-text';
import BulletList from '@tiptap/extension-bullet-list';
import Bold from '@tiptap/extension-bold';
import Italic from '@tiptap/extension-italic';
import Strike from '@tiptap/extension-strike';
import HardBreak from '@tiptap/extension-hard-break';
import Collaboration from '@tiptap/extension-collaboration';
import CollaborationCaret from '@tiptap/extension-collaboration-caret';

import { Doc as YDoc } from 'yjs';
import { HocuspocusProvider } from '@hocuspocus/provider';

import { CustomListItem } from './extendedItems';
import { formatShortcuts, markerShortcuts } from './keybordShortcuts';

export default function createCollaborationExtensions(
  ydoc: YDoc,
  provider: HocuspocusProvider,
) {
  return  [
    Document,
    BulletList,
    CustomListItem,
    Paragraph,
    Text,
    HardBreak,
    Bold,
    Italic,
    Strike,
    formatShortcuts,
    markerShortcuts,
    Collaboration.configure({
      document: ydoc,
    }),
    CollaborationCaret.configure({
      provider,
      user: {
        name: '山田太郎',
        color: '#ff0000',
      }, // いずれ実際のユーザー情報を取得するように変更する
    }),
  ]
}