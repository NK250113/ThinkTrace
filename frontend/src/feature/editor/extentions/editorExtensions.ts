import Document from '@tiptap/extension-document';
import Paragraph from '@tiptap/extension-paragraph';
import Text from '@tiptap/extension-text';
import BulletList from '@tiptap/extension-bullet-list';
import Bold from '@tiptap/extension-bold';
import Italic from '@tiptap/extension-italic';
import Strike from '@tiptap/extension-strike';
import HardBreak from '@tiptap/extension-hard-break';
import Collaboration from '@tiptap/extension-collaboration'

import { CustomListItem } from './extendedItems';
import { formatShortcuts, markerShortcuts } from './keybordShortcuts';

import { ydoc } from '@/lib/yjs/createYDoc';

export const editorExtensions = [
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
]