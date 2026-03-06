def check_message(path: str) -> bool:
    """
    Return True if `msgcheck` would return 0 for the file at the specified path,
    return False otherwise.
    :param path: The file path.
    :return: True or False.
    """
    with open(path, 'rb') as reader:
        str_file = reader.read()
    first = int.from_bytes(str_file[0:1], byteorder='little', signed=True)
    to_compare = str_file[1]
    to_xor = 0x51
    i = 0
    while i < first:
        if (i+2) < len(str_file):
            to_xor ^= str_file[i+2]
            i += 1
        else:
            break # Xor with 0 dosen't change the value

    return to_xor == to_compare
    raise NotImplementedError()


def main(argv):
    if len(argv) != 2:
        print('USAGE: python {} <msg-file>'.format(argv[0]))
        return -1
    path = argv[1]
    if check_message(path):
        print('valid message')
        return 0
    else:
        print('invalid message')
        return 1


if __name__ == '__main__':
    import sys
    sys.exit(main(sys.argv))
