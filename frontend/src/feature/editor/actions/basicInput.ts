import { Editor } from '@tiptap/react'
import { TextSelection } from '@tiptap/pm/state';
import { MarkerId } from '../markerCatalog'

const getListItemNode = (editor: Editor) => {
  const { state } = editor
  const { $from } = state.selection
  for (let i = $from.depth; i > 0; i--) {
    if ($from.node(i).type.name === 'listItem') {
      return $from.node(i);
    }
  }
  return null;
}
export const simpleSplit = (editor: Editor): boolean => {
  const { state } = editor
  const { $from, empty } = state.selection
  if (
    empty &&
    $from.parent.content.size === 0 &&
    $from.parent.type.name === 'paragraph'
  ) {
    // 空の段落はsplitListItemの挙動が特殊なので新しいListItemを作って挿入する
    const listItemNode = getListItemNode(editor);
    return editor.commands.insertContent({
      type: 'listItem',
      attrs: listItemNode?.attrs,
      content: [{"type": "paragraph"}]
    })
  }
  // 基本は同じListItemで分割する
  return editor.commands.splitListItem('listItem');
}


export const enterBehaviors = (editor: Editor): boolean => {
  const listItem = getListItemNode(editor);
  const marker = listItem?.attrs.marker

  switch (marker) {
    case "Hypothesis":
    case "question":
      return createValley(editor, "Summary");
    case "comPare":
      return createValley(editor, "comPare");

    case "Goal":
      return createSlope(editor, "Method")
    case "If":
      return createSlope(editor, "list")

    case "important":
    case "Reference":
    case "quote":
      return splitWithMarker(editor, "list");
    default:
      return simpleSplit(editor);
  }
}

function splitWithMarker(editor: Editor, marker: MarkerId): boolean {
  // ListItemのmarkerを保持する、それ以外はsimpleSplitと同じ
  const { state } = editor
  const { $from, empty } = state.selection
  if (
    empty &&
    $from.parent.content.size === 0 &&
    $from.parent.type.name === 'paragraph'
  ) {
    return editor.commands.insertContent({
      type: 'listItem',
      attrs: {marker: marker},
      content: [{"type": "paragraph"}]
    })
  }
  // 基本は同じListItemで分割する
  return editor.commands.splitListItem('listItem', {marker: marker});
}

function createValley(editor: Editor, marker: MarkerId): boolean {
  const { state, view } = editor
  const { selection } = state
  const { $from } = selection

  const listItemType = state.schema.nodes.listItem
  const bulletListType = state.schema.nodes.bulletList

  // Paragraphの後半を取得
  const paragraph = $from.node($from.depth)
  const offset = $from.parentOffset
  const after = paragraph.cut(offset)

  // 内側の ListItem と BulletList を作成
  const innerItem = listItemType.createAndFill({ marker: "list" })
  const nestedList = bulletListType.createAndFill(null, innerItem)
  if (!nestedList) return false

  // 新しい外側 ListItem を作成
  const outerItem = listItemType.createAndFill({ marker: marker }, after)
  if (!outerItem) return false

  // トランザクション処理の開始
  const tr = state.tr
  const paragraphEnd = $from.end($from.depth);

  // 元の Paragraph の後半を削除
  tr.delete($from.pos, paragraphEnd);

  // 入れ子リストを挿入
  // 削除分だけ位置が前に移動する
  const deleteRange = paragraphEnd - $from.pos

  // 挿入前の位置をそれぞれ取得
  const nestedListPos = $from.after($from.depth + 1);
  const outerItemPos = $from.after($from.depth) - deleteRange;

  tr.insert(outerItemPos, outerItem)
  tr.insert(nestedListPos, nestedList)

  // 新しい内側 Paragraph にカーソルを移動
  const cursorPos = nestedListPos + deleteRange + 3

  tr.setSelection(
    TextSelection.near(tr.doc.resolve(cursorPos), 1),
  )

  view.dispatch(tr.scrollIntoView())
  return true
}

function createSlope(editor: Editor, marker: MarkerId): boolean {
  const { state, view } = editor;
  const { selection } = state;
  const { $from } = selection;

  const listItemType = state.schema.nodes.listItem;
  const bulletListType = state.schema.nodes.bulletList;

  // Paragraphの後半を取得
  const paragraph = $from.node($from.depth);
  const after = paragraph.cut($from.parentOffset);

  // 内側の ListItem と BulletList を作成
  const innerItem = listItemType.createAndFill({ marker: marker }, after);
  const nestedList = bulletListType.createAndFill(null, innerItem);
  if (!nestedList) return false;

  // トランザクション処理の開始
  const tr = state.tr
  const paragraphEnd = $from.end($from.depth);

  // 元の Paragraph の後半を削除
  tr.delete($from.pos, paragraphEnd);

  // 入れ子リストを挿入
  // 削除分だけ位置が前に移動する
  const deleteRange = paragraphEnd - $from.pos
  const insertPos = $from.after($from.depth) - deleteRange;

  tr.insert(insertPos, nestedList);

  // 新しい内側 Paragraph にカーソルを移動
  const cursorPos = insertPos + deleteRange + 3

  tr.setSelection(
    TextSelection.near(tr.doc.resolve(cursorPos), 1),
  )

  view.dispatch(tr.scrollIntoView())
  return true
}
