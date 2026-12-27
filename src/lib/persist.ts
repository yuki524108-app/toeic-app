/** ブラウザに、保存データを自動削除の対象から外すよう頼む。認められたら true。非対応・失敗は false。 */
export async function requestPersistentStorage(): Promise<boolean> {
  try {
    if (!navigator.storage?.persist) return false;
    return (await navigator.storage.persisted()) || (await navigator.storage.persist());
  } catch {
    return false;
  }
}
