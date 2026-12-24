import { useEditor, EditorContent } from '@tiptap/react';
import { editorExtensions } from './extentions/editorExtensions';

import './style.css'

export default function useThinkEditor() {
  const editor = useEditor({
    extensions: editorExtensions,
  })
  return editor;
}