def fix_message_data(data: bytes) -> bytes:
    """
    Implement this function to return the "fixed" message content. This message
    should have minimal differences from the original message, but should pass
    the check of `msgcheck`.

    The fix in this file should be *different* than the fix in q1b.py.

    :param data: The source message data.
    :return: The fixed message data.
    """
    to_change_possibly = int.from_bytes(data[0:1], byteorder='little', signed=True)
    to_compare = data[1]
    to_xor = 0x51
    if to_xor == to_compare: 
        return bytes([0]) + data[1:]
    i = 0
    while True:
        if (i+2) < len(data):
            to_xor ^= data[i+2]
            if to_xor == to_compare:
                return bytes([i+1]) + data[1:]
            i += 1
        else: # need to add byte in the end of the message (actually, location doesn't matter).
            new =  to_xor ^ to_compare
            break;
    return bytes([i+2]) + data[1:] + chr(new).encode()
    raise NotImplementedError()


def fix_message(path):
    with open(path, 'rb') as reader:
        data = reader.read()
    fixed_data = fix_message_data(data)
    with open(path + '.fixed', 'wb') as writer:
        writer.write(fixed_data)


def main(argv):
    if len(argv) != 2:
        print('USAGE: python {} <msg-file>'.format(argv[0]))
        return -1
    path = argv[1]
    fix_message(path)
    print('done')


if __name__ == '__main__':
    import sys
    sys.exit(main(sys.argv))
