import { useEditor, EditorContent } from '@tiptap/react'
import { editorExtensions } from './extentions/editorExtensions'

import './style.css'

export const editor = useEditor({
  extensions: editorExtensions,
  content: `
    <ul>
      <li><p>項目1</p></li>
      <li><p>項目2</p></li>
    </ul>
  `,
})
type EditorProps = {
  className?: string;
}
export default function Editor({className=""}: EditorProps) {
  if (!editor) return null

  return (
    <div>
      <EditorContent editor={editor} className={`p-8 ${className}`}/>
      <button onClick={()=>{console.log(editor.commands.toggleBulletList())}}>リストに</button>
      <button onClick={()=>{console.log(editor.getJSON())}}>JSONを出力</button>
    </div>
  )
}