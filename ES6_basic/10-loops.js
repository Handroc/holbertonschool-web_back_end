export default function appendToEachArrayValue(array, appendString) {
  for (const [index, value] of array.entries()) {
    if (index in array) {
      // eslint-disable-next-line no-param-reassign
      array[index] = appendString + value;
    }
  }

  return array;
}
